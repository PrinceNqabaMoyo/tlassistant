import React from 'react';
import {
  Radio,
  AlertCircle,
  CheckCircle2,
  FileText,
  Send,
  FileSpreadsheet,
  UserPlus,
  Download,
  Search,
  CreditCard,
  Clock,
  AlertTriangle,
  Sparkles,
  Filter,
  Eye,
  Check,
  X,
  FileCheck,
  Building2,
  UploadCloud,
} from 'lucide-react';
import { getCapsLevel } from './schoolAdminStaticData';

export function SchoolMisconceptionsPanel({
  misconceptionGradeFilter,
  setMisconceptionGradeFilter,
  filteredMisconceptions,
  broadcastedDrills,
  setActivePreviewDrill,
  handleBroadcastRemedialDrill,
}) {
  return (
    <section className="space-y-6">
      <div className="bg-white border border-slate-200/90 rounded-2xl p-5 shadow-xs">
        <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4 mb-4">
          <div>
            <div className="flex items-center space-x-2">
              <Radio className="w-5 h-5 text-rose-600 animate-pulse" />
              <h2 className="text-lg font-bold text-slate-900 font-afacad">
                School-Wide Misconception Directives &amp; Remedial Broadcast
              </h2>
            </div>
            <p className="text-xs text-slate-500 mt-0.5">
              Isolate high-failure exam misconceptions across grades and dispatch 1-click 5-minute remedial micro-drills.
            </p>
          </div>

          <div className="flex items-center space-x-2">
            <span className="text-xs font-semibold text-slate-500">Filter Grade:</span>
            <div className="flex space-x-1 bg-slate-100 p-1 rounded-xl border border-slate-200 text-xs">
              {['all', '9', '10', '11', '12'].map((gr) => (
                <button
                  key={gr}
                  type="button"
                  onClick={() => setMisconceptionGradeFilter(gr)}
                  className={`px-3 py-1 rounded-lg transition-colors cursor-pointer ${
                    misconceptionGradeFilter === gr
                      ? 'bg-white text-slate-900 shadow-xs font-semibold'
                      : 'text-slate-600 hover:text-slate-900'
                  }`}
                >
                  {gr === 'all' ? 'All' : `Gr ${gr}`}
                </button>
              ))}
            </div>
          </div>
        </div>

        <div className="bg-rose-50 border border-rose-200 rounded-xl p-3 flex items-start space-x-3 text-xs text-rose-800">
          <AlertCircle className="w-4 h-4 text-rose-600 shrink-0 mt-0.5" />
          <div>
            <span className="font-bold">Active Diagnostic Finding:</span> Output VAT inversion on Debtors Allowances (Grade 10 Accounting) and Internal Resistance Lost Volts (Grade 12 Physics) are currently the highest-risk exam blockers.
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
        {filteredMisconceptions.map((misc) => {
          const broadcastState = broadcastedDrills[misc.id];
          const isCritical = misc.severity === 'critical';

          return (
            <div
              key={misc.id}
              className={`bg-white border rounded-2xl p-5 shadow-xs transition-all flex flex-col justify-between ${
                isCritical ? 'border-rose-200' : 'border-slate-200/90'
              }`}
            >
              <div>
                <div className="flex items-center justify-between gap-2 mb-3">
                  <div className="flex items-center space-x-2">
                    <span className="px-2.5 py-0.5 rounded-md text-xs font-bold bg-slate-100 text-slate-800 font-mono">
                      GRADE {misc.grade} • {misc.subject}
                    </span>
                    <span className="text-[11px] font-mono text-slate-400">{misc.capsWeighting}</span>
                  </div>
                  <span
                    className={`px-2.5 py-0.5 rounded-full text-xs font-semibold ${
                      isCritical ? 'bg-rose-100 text-rose-800' : 'bg-amber-100 text-amber-800'
                    }`}
                  >
                    {misc.severityLabel}
                  </span>
                </div>

                <h3 className="text-base font-bold text-slate-900 font-afacad mb-1.5">{misc.title}</h3>
                <div className="text-xs font-semibold text-rose-700 mb-2">{misc.summary}</div>
                <p className="text-xs text-slate-600 leading-relaxed mb-4">{misc.explanation}</p>

                <div className="bg-slate-50 border border-slate-200/80 rounded-xl p-3 mb-4 space-y-1.5 text-xs">
                  <div className="flex items-center justify-between text-slate-500">
                    <span>Target Classes:</span>
                    <span className="font-semibold text-slate-800">
                      {misc.affectedClasses.join(', ')} ({misc.affectedCount} enrolled)
                    </span>
                  </div>
                  <div className="flex items-center justify-between text-slate-500">
                    <span>Remedial Micro-Drill:</span>
                    <span className="font-medium text-[#13519C]">
                      {misc.drillQuestions.length} Diagnostic Questions (5 min)
                    </span>
                  </div>
                </div>

                {broadcastState && (
                  <div className="mb-4 bg-emerald-50 border border-emerald-200 rounded-xl p-3 flex items-center justify-between text-xs text-emerald-800">
                    <div className="flex items-center space-x-2">
                      <CheckCircle2 className="w-4 h-4 text-emerald-600" />
                      <span>
                        <strong>Broadcast Active</strong> • Dispatched at {broadcastState.timestamp}
                      </span>
                    </div>
                    <span className="font-mono font-bold text-emerald-900">
                      {broadcastState.enrolledCount} Learners Notified
                    </span>
                  </div>
                )}
              </div>

              <div className="pt-3 border-t border-slate-100 flex items-center justify-between gap-3">
                <button
                  type="button"
                  onClick={() => setActivePreviewDrill(misc)}
                  className="inline-flex items-center space-x-1.5 text-xs font-semibold text-slate-600 hover:text-slate-900 p-2 rounded-lg hover:bg-slate-100 transition-colors cursor-pointer"
                >
                  <FileText className="w-3.5 h-3.5" />
                  <span>Inspect Questions</span>
                </button>

                <button
                  type="button"
                  onClick={() => handleBroadcastRemedialDrill(misc)}
                  className={`inline-flex items-center space-x-2 px-4 py-2 rounded-xl text-xs font-bold transition-all shadow-xs cursor-pointer ${
                    broadcastState
                      ? 'bg-emerald-600 hover:bg-emerald-700 text-white'
                      : 'bg-rose-600 hover:bg-rose-700 text-white'
                  }`}
                >
                  <Send className="w-3.5 h-3.5" />
                  <span>{broadcastState ? 'Re-Broadcast Drill' : 'Broadcast Remedial Drill'}</span>
                </button>
              </div>
            </div>
          );
        })}
      </div>
    </section>
  );
}

export function SchoolSasamsPanel({
  selectedTerm,
  setIsEnrollModalOpen,
  handleExportSASAMS,
  isExporting,
  sasamsAnalytics,
  sasamsSearch,
  setSasamsSearch,
  sasamsGradeFilter,
  setSasamsGradeFilter,
  sasamsSubjectFilter,
  setSasamsSubjectFilter,
  sasamsLevelFilter,
  setSasamsLevelFilter,
  filteredMarks,
}) {
  return (
    <section className="space-y-6">
      <div className="bg-white border border-slate-200/90 rounded-2xl p-5 shadow-xs">
        <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4 mb-5">
          <div>
            <div className="flex items-center space-x-2">
              <FileSpreadsheet className="w-5 h-5 text-emerald-600" />
              <h2 className="text-lg font-bold text-slate-900 font-afacad">
                Official SASAMS Mark Collation &amp; Verification — Term {selectedTerm}
              </h2>
            </div>
            <p className="text-xs text-slate-500 mt-0.5">
              Aggregates continuous formative drills (40%) and formal term assessments (60%) into official administration CSV exports.
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-3">
            <button
              type="button"
              onClick={() => setIsEnrollModalOpen(true)}
              className="inline-flex items-center space-x-2 bg-[#13519C] hover:bg-[#0f407c] text-white px-4 py-2.5 rounded-xl text-xs font-bold shadow-xs transition-colors cursor-pointer"
            >
              <UserPlus className="w-4 h-4" />
              <span>Enroll Learner onto Records</span>
            </button>
            <button
              type="button"
              data-testid="btn-export-sasams-csv"
              onClick={handleExportSASAMS}
              disabled={isExporting}
              className="inline-flex items-center space-x-2 bg-emerald-600 hover:bg-emerald-700 text-white px-4 py-2.5 rounded-xl text-xs font-bold shadow-xs transition-colors cursor-pointer"
            >
              <Download className="w-4 h-4" />
              <span>{isExporting ? 'Generating SASAMS File...' : '📥 Export to SASAMS (CSV)'}</span>
            </button>
          </div>
        </div>

        <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 bg-slate-50 border border-slate-100 rounded-xl p-3 mb-5">
          <div>
            <div className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider">Marks Collated</div>
            <div className="text-lg font-bold text-slate-900 font-afacad mt-0.5">{sasamsAnalytics.count} Learners</div>
          </div>
          <div>
            <div className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider">Filtered Average</div>
            <div className="text-lg font-bold text-[#13519C] font-mono mt-0.5">{sasamsAnalytics.average}%</div>
          </div>
          <div>
            <div className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider">Pass Rate (&gt;= Lvl 4)</div>
            <div className="text-lg font-bold text-emerald-600 font-mono mt-0.5">{sasamsAnalytics.passRate}%</div>
          </div>
          <div>
            <div className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider">Level 7 Distinctions</div>
            <div className="text-lg font-bold text-purple-600 font-mono mt-0.5">{sasamsAnalytics.distinctionRate}%</div>
          </div>
        </div>

        <div className="flex flex-wrap items-center gap-3 pt-3 border-t border-slate-100">
          <div className="relative flex-1 min-w-[200px] max-w-xs">
            <Search className="w-3.5 h-3.5 text-slate-400 absolute left-3 top-2.5" />
            <input
              type="text"
              placeholder="Search learner name or LURITS..."
              value={sasamsSearch}
              onChange={(e) => setSasamsSearch(e.target.value)}
              className="w-full bg-slate-100 border border-slate-200 rounded-xl text-xs pl-8 pr-3 py-2 text-slate-800"
            />
          </div>

          <select
            value={sasamsGradeFilter}
            onChange={(e) => setSasamsGradeFilter(e.target.value)}
            className="bg-slate-100 border border-slate-200 rounded-lg text-xs px-2.5 py-1.5 text-slate-700"
          >
            <option value="all">All Grades</option>
            <option value="7">Grade 7</option>
            <option value="8">Grade 8</option>
            <option value="9">Grade 9</option>
            <option value="10">Grade 10</option>
            <option value="11">Grade 11</option>
            <option value="12">Grade 12</option>
          </select>

          <select
            value={sasamsSubjectFilter}
            onChange={(e) => setSasamsSubjectFilter(e.target.value)}
            className="bg-slate-100 border border-slate-200 rounded-lg text-xs px-2.5 py-1.5 text-slate-700"
          >
            <option value="all">All Subjects</option>
            <option value="Accounting">Accounting</option>
            <option value="Mathematics">Mathematics</option>
            <option value="Physical Sciences">Physical Sciences</option>
            <option value="Life Sciences">Life Sciences</option>
            <option value="Business Studies">Business Studies</option>
            <option value="EMS">EMS</option>
          </select>

          <select
            value={sasamsLevelFilter}
            onChange={(e) => setSasamsLevelFilter(e.target.value)}
            className="bg-slate-100 border border-slate-200 rounded-lg text-xs px-2.5 py-1.5 text-slate-700"
          >
            <option value="all">All Levels (1–7)</option>
            <option value="7">Level 7 Distinctions</option>
            <option value="pass">Passing Marks (Lvl 4–7)</option>
            <option value="atRisk">At-Risk Learners (Lvl 1–2)</option>
          </select>

          <div className="ml-auto text-xs text-slate-500">
            Showing <strong className="font-mono text-slate-800">{filteredMarks.length}</strong> records
          </div>
        </div>
      </div>

      <div className="bg-white border border-slate-200/90 rounded-2xl shadow-xs overflow-hidden">
        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs text-slate-600">
            <thead className="bg-slate-50 text-slate-700 uppercase font-semibold text-[11px] tracking-wider border-b border-slate-200">
              <tr>
                <th className="py-3.5 px-4">Learner Name</th>
                <th className="py-3.5 px-4">LURITS No.</th>
                <th className="py-3.5 px-4">Class</th>
                <th className="py-3.5 px-4">Subject</th>
                <th className="py-3.5 px-4 text-center">Formative (40%)</th>
                <th className="py-3.5 px-4 text-center">Formal Exam (60%)</th>
                <th className="py-3.5 px-4 text-center">Term Mark</th>
                <th className="py-3.5 px-4">Curriculum Level</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {filteredMarks.map((row) => {
                const lvl = getCapsLevel(row.termMark);
                return (
                  <tr key={row.id} className="hover:bg-slate-50/80 transition-colors">
                    <td className="py-3.5 px-4">
                      <div className="flex items-center gap-2.5">
                        <div className="w-8 h-8 rounded-full bg-blue-50 text-[#13519C] border border-blue-200 flex items-center justify-center font-mono font-bold text-xs shrink-0">
                          {((row.firstName?.[0] || 'L') + (row.surname?.[0] || 'K')).toUpperCase()}
                        </div>
                        <div>
                          <div className="font-bold text-slate-900 text-sm font-afacad leading-tight">
                            {row.surname}, {row.firstName}
                          </div>
                          <div className="text-[10px] text-slate-400 font-mono">EMIS {row.emis}</div>
                        </div>
                      </div>
                    </td>
                    <td className="py-3.5 px-4 font-mono text-slate-600 text-xs">{row.lurits}</td>
                    <td className="py-3.5 px-4">
                      <span className="px-2 py-0.5 rounded-md bg-slate-100 text-slate-800 font-mono font-medium border border-slate-200 text-xs">
                        {row.class}
                      </span>
                    </td>
                    <td className="py-3.5 px-4 font-medium text-slate-800">{row.subject}</td>
                    <td className="py-3.5 px-4 text-center font-mono text-slate-700">{row.formativeScore}%</td>
                    <td className="py-3.5 px-4 text-center font-mono text-slate-700">{row.formalExamScore}%</td>
                    <td className="py-3.5 px-4 text-center">
                      <span className="font-mono font-bold text-sm text-slate-900">{row.termMark}%</span>
                    </td>
                    <td className="py-3.5 px-4">
                      <span className={`inline-flex items-center space-x-1.5 px-2.5 py-1 rounded-md text-xs font-semibold border ${lvl.badge}`}>
                        <span className="font-mono font-bold">Lvl {lvl.level}</span>
                        <span>•</span>
                        <span>{lvl.label}</span>
                      </span>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </div>
    </section>
  );
}

export function SchoolPaymentsPanel({
  popSubmissions,
  popSearch,
  setPopSearch,
  popStatusFilter,
  setPopStatusFilter,
  filteredPopSubmissions,
  setSelectedSlipModal,
  handleConfirmAndUnlock,
  handleRejectAndRevoke,
}) {
  return (
    <section className="space-y-6">
      <div className="bg-white border border-slate-200/90 rounded-2xl p-6 shadow-xs flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div className="flex items-center space-x-2.5">
          <span className="w-8 h-8 rounded-xl bg-emerald-50 text-emerald-600 border border-emerald-200/60 flex items-center justify-center">
            <CreditCard className="w-4 h-4" />
          </span>
          <div>
            <h2 className="text-xl font-bold text-slate-900 font-afacad">
              Proof of Payment Audit &amp; Reconciliation
            </h2>
            <p className="text-xs text-slate-500">
              Access Bank South Africa (Account 410 882 9104) transfer reconciliation.
            </p>
          </div>
        </div>
        <div className="px-3.5 py-1.5 rounded-xl bg-slate-50 border border-slate-200 text-xs font-mono text-slate-600">
          Target: <strong className="text-slate-900">Access Bank • 4108829104</strong>
        </div>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <div className="bg-white border border-slate-200/90 rounded-2xl p-4 shadow-xs">
          <div className="flex items-center justify-between">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Verified</span>
            <CheckCircle2 className="w-4 h-4 text-emerald-600" />
          </div>
          <div className="text-2xl font-black text-slate-900 font-afacad mt-2">
            R
            {popSubmissions
              .filter((s) => s.status === 'approved')
              .reduce((acc, curr) => acc + parseFloat(curr.amount.replace(/[^0-9.]/g, '')), 0)
              .toLocaleString('en-ZA', { minimumFractionDigits: 2 })}
          </div>
        </div>
        <div className="bg-white border border-slate-200/90 rounded-2xl p-4 shadow-xs">
          <div className="flex items-center justify-between">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Grace Active</span>
            <Clock className="w-4 h-4 text-amber-600" />
          </div>
          <div className="text-2xl font-black text-slate-900 font-afacad mt-2">
            {popSubmissions.filter((s) => s.status === 'grace').length}
          </div>
        </div>
        <div className="bg-white border border-slate-200/90 rounded-2xl p-4 shadow-xs">
          <div className="flex items-center justify-between">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Flagged</span>
            <AlertTriangle className="w-4 h-4 text-rose-600" />
          </div>
          <div className="text-2xl font-black text-slate-900 font-afacad mt-2">
            {popSubmissions.filter((s) => s.status === 'flagged').length}
          </div>
        </div>
        <div className="bg-white border border-slate-200/90 rounded-2xl p-4 shadow-xs">
          <div className="flex items-center justify-between">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider">OCR Precision</span>
            <Sparkles className="w-4 h-4 text-[#13519C]" />
          </div>
          <div className="text-2xl font-black text-slate-900 font-afacad mt-2">98.4%</div>
        </div>
      </div>

      <div className="bg-white border border-slate-200/90 rounded-2xl p-4 shadow-xs flex flex-col md:flex-row gap-3 items-center justify-between">
        <div className="relative w-full md:w-80">
          <Search className="w-4 h-4 absolute left-3 top-2.5 text-slate-400" />
          <input
            type="text"
            value={popSearch}
            onChange={(e) => setPopSearch(e.target.value)}
            placeholder="Search learner, email, or reference..."
            className="w-full pl-9 pr-3 py-2 rounded-xl bg-slate-50 border border-slate-200 text-xs text-slate-900"
          />
        </div>
        <div className="flex items-center gap-2">
          <Filter className="w-4 h-4 text-slate-400" />
          <select
            value={popStatusFilter}
            onChange={(e) => setPopStatusFilter(e.target.value)}
            className="px-3 py-2 rounded-xl bg-slate-50 border border-slate-200 text-xs text-slate-700 font-semibold"
          >
            <option value="all">All Submissions</option>
            <option value="pending">Pending Review &amp; Grace</option>
            <option value="approved">Verified (Approved)</option>
            <option value="flagged">Flagged</option>
            <option value="rejected">Rejected</option>
          </select>
        </div>
      </div>

      <div className="bg-white border border-slate-200/90 rounded-2xl shadow-xs overflow-hidden">
        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs text-slate-600">
            <thead className="bg-slate-50 text-slate-700 uppercase font-semibold text-[11px] tracking-wider border-b border-slate-200">
              <tr>
                <th className="py-3.5 px-4">Learner &amp; Contact</th>
                <th className="py-3.5 px-4">Upload Date</th>
                <th className="py-3.5 px-4">Plan &amp; Amount</th>
                <th className="py-3.5 px-4">Reference</th>
                <th className="py-3.5 px-4">Audit Status</th>
                <th className="py-3.5 px-4 text-right">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {filteredPopSubmissions.map((row) => (
                <tr key={row.id} data-testid={`school-pop-row-${row.id}`} className="hover:bg-slate-50/80">
                  <td className="py-3.5 px-4">
                    <div className="font-bold text-slate-900 text-sm font-afacad">{row.learnerName}</div>
                    <div className="text-[11px] text-slate-400 font-mono">{row.email}</div>
                  </td>
                  <td className="py-3.5 px-4 font-semibold text-slate-800">{row.uploadDateTime}</td>
                  <td className="py-3.5 px-4">
                    <div className="font-bold text-slate-900 font-mono">{row.amount}</div>
                    <div className="text-[11px] text-[#13519C]">{row.planName}</div>
                  </td>
                  <td className="py-3.5 px-4 font-mono font-bold text-emerald-700">{row.reference}</td>
                  <td className="py-3.5 px-4">
                    <span className="px-2.5 py-1 rounded-full text-xs font-bold bg-slate-100 text-slate-700">
                      {row.aiBadgeText}
                    </span>
                  </td>
                  <td className="py-3.5 px-4 text-right">
                    <div className="flex items-center justify-end gap-1.5">
                      <button
                        type="button"
                        onClick={() => setSelectedSlipModal(row)}
                        className="px-2.5 py-1.5 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-semibold cursor-pointer flex items-center gap-1"
                      >
                        <Eye className="w-3.5 h-3.5" />
                        <span>View Slip</span>
                      </button>
                      {row.status !== 'approved' && (
                        <button
                          type="button"
                          onClick={() => handleConfirmAndUnlock(row.id)}
                          className="px-2.5 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold cursor-pointer flex items-center gap-1"
                        >
                          <Check className="w-3.5 h-3.5" />
                          <span>Confirm</span>
                        </button>
                      )}
                      {row.status !== 'rejected' && (
                        <button
                          type="button"
                          onClick={() => handleRejectAndRevoke(row.id)}
                          className="px-2 py-1.5 rounded-lg hover:bg-rose-50 text-rose-600 text-xs font-semibold cursor-pointer"
                        >
                          Reject
                        </button>
                      )}
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </section>
  );
}

export function DrillPreviewModal({ activePreviewDrill, onClose, handleBroadcastRemedialDrill }) {
  if (!activePreviewDrill) return null;
  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/50 backdrop-blur-xs">
      <div className="bg-white rounded-2xl max-w-xl w-full border border-slate-200 shadow-2xl p-6 relative max-h-[85vh] overflow-y-auto">
        <button type="button" onClick={onClose} className="absolute top-4 right-4 text-slate-400 hover:text-slate-600 p-1">
          <X className="w-5 h-5" />
        </button>
        <h3 className="text-xl font-bold text-slate-900 font-afacad mb-1">{activePreviewDrill.remedialDrillTitle}</h3>
        <p className="text-xs text-slate-500 mb-4">
          Grade {activePreviewDrill.grade} {activePreviewDrill.subject}
        </p>
        <div className="space-y-3 mb-5">
          {activePreviewDrill.drillQuestions.map((qItem, idx) => (
            <div key={idx} className="bg-slate-50 border border-slate-200 rounded-xl p-3.5 text-xs space-y-2">
              <div className="font-bold text-slate-800">Q{idx + 1}: {qItem.q}</div>
              <div className="text-emerald-700 font-semibold">Answer: {qItem.answer}</div>
              <div className="text-slate-600">{qItem.explanation}</div>
            </div>
          ))}
        </div>
        <div className="flex justify-end gap-2">
          <button type="button" onClick={onClose} className="px-3 py-1.5 text-xs font-semibold text-slate-600">
            Close
          </button>
          <button
            type="button"
            onClick={() => {
              handleBroadcastRemedialDrill(activePreviewDrill);
              onClose();
            }}
            className="bg-rose-600 hover:bg-rose-700 text-white px-4 py-2 rounded-xl text-xs font-bold cursor-pointer"
          >
            Broadcast to Grade {activePreviewDrill.grade}
          </button>
        </div>
      </div>
    </div>
  );
}

export function PopSlipInspectorModal({
  selectedSlipModal,
  onClose,
  handleConfirmAndUnlock,
  handleRejectAndRevoke,
}) {
  if (!selectedSlipModal) return null;
  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/60 backdrop-blur-xs">
      <div className="bg-white rounded-2xl max-w-xl w-full border border-slate-200 shadow-2xl p-6 relative">
        <button type="button" onClick={onClose} className="absolute top-4 right-4 text-slate-400 hover:text-slate-600 p-1">
          <X className="w-5 h-5" />
        </button>
        <div className="flex items-center space-x-3 mb-4">
          <FileCheck className="w-6 h-6 text-emerald-600" />
          <div>
            <h3 className="text-xl font-bold text-slate-900 font-afacad">Access Bank Slip Inspection</h3>
            <p className="text-xs text-slate-500 font-mono">
              {selectedSlipModal.receiptFileName} • {selectedSlipModal.reference}
            </p>
          </div>
        </div>
        <div className="bg-slate-50 border border-slate-200 rounded-xl p-4 text-xs space-y-2 mb-5">
          <div className="flex justify-between">
            <span>Learner:</span>
            <strong>{selectedSlipModal.learnerName}</strong>
          </div>
          <div className="flex justify-between">
            <span>Amount:</span>
            <strong className="font-mono text-emerald-700">{selectedSlipModal.amount}</strong>
          </div>
          <p className="text-slate-600 pt-2 border-t border-slate-200">{selectedSlipModal.aiNotes}</p>
        </div>
        <div className="flex justify-between gap-2">
          <button
            type="button"
            onClick={() => handleRejectAndRevoke(selectedSlipModal.id)}
            className="px-4 py-2 rounded-xl bg-rose-50 text-rose-700 text-xs font-bold cursor-pointer"
          >
            Reject &amp; Revoke
          </button>
          <button
            type="button"
            onClick={() => handleConfirmAndUnlock(selectedSlipModal.id)}
            className="px-4 py-2 rounded-xl bg-emerald-600 text-white text-xs font-bold cursor-pointer"
          >
            Confirm Transfer
          </button>
        </div>
      </div>
    </div>
  );
}

export function EnrollStudentModal({
  isOpen,
  onClose,
  newStudentEnrollForm,
  setNewStudentEnrollForm,
  handleEnrollNewStudent,
}) {
  if (!isOpen) return null;
  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/40 backdrop-blur-xs">
      <div className="bg-white rounded-2xl border border-slate-200 shadow-2xl w-full max-w-lg p-6">
        <div className="flex items-center justify-between pb-4 border-b border-slate-100">
          <h3 className="text-lg font-bold text-slate-900 font-afacad">Enroll Learner onto School Records</h3>
          <button type="button" onClick={onClose} className="p-1 text-slate-400 hover:text-slate-600">
            <X className="w-5 h-5" />
          </button>
        </div>
        <form onSubmit={handleEnrollNewStudent} className="space-y-4 pt-4 text-xs">
          <div className="grid grid-cols-2 gap-3">
            <div>
              <label className="block text-slate-700 font-semibold mb-1">First Name *</label>
              <input
                type="text"
                required
                value={newStudentEnrollForm.firstName}
                onChange={(e) => setNewStudentEnrollForm((p) => ({ ...p, firstName: e.target.value }))}
                className="w-full bg-slate-50 border border-slate-200 rounded-lg p-2"
              />
            </div>
            <div>
              <label className="block text-slate-700 font-semibold mb-1">Surname *</label>
              <input
                type="text"
                required
                value={newStudentEnrollForm.surname}
                onChange={(e) => setNewStudentEnrollForm((p) => ({ ...p, surname: e.target.value }))}
                className="w-full bg-slate-50 border border-slate-200 rounded-lg p-2"
              />
            </div>
          </div>
          <div className="grid grid-cols-3 gap-3">
            <select
              value={newStudentEnrollForm.grade}
              onChange={(e) => setNewStudentEnrollForm((p) => ({ ...p, grade: e.target.value }))}
              className="bg-slate-50 border border-slate-200 rounded-lg p-2"
            >
              {['7', '8', '9', '10', '11', '12'].map((g) => (
                <option key={g} value={g}>Grade {g}</option>
              ))}
            </select>
            <input
              type="text"
              value={newStudentEnrollForm.className}
              onChange={(e) => setNewStudentEnrollForm((p) => ({ ...p, className: e.target.value }))}
              className="bg-slate-50 border border-slate-200 rounded-lg p-2"
              placeholder="10A"
            />
            <select
              value={newStudentEnrollForm.subject}
              onChange={(e) => setNewStudentEnrollForm((p) => ({ ...p, subject: e.target.value }))}
              className="bg-slate-50 border border-slate-200 rounded-lg p-2"
            >
              {['Accounting', 'Mathematics', 'Physical Sciences', 'Life Sciences', 'Business Studies', 'EMS'].map((s) => (
                <option key={s} value={s}>{s}</option>
              ))}
            </select>
          </div>
          <div className="flex justify-end gap-2 pt-3 border-t border-slate-100">
            <button type="button" onClick={onClose} className="px-4 py-2 rounded-xl border border-slate-200">
              Cancel
            </button>
            <button type="submit" className="px-5 py-2 rounded-xl bg-[#13519C] text-white font-bold cursor-pointer">
              Confirm Enrollment
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

export function BulkPopUploadModal({
  isOpen,
  onClose,
  currentUser,
  bulkPopRef,
  setBulkPopRef,
  setBulkPopFile,
  isSubmittingBulkPop,
  handleSubmitBulkPop,
}) {
  if (!isOpen) return null;
  return (
    <div
      data-testid="modal-school-bulk-pop"
      className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/60 backdrop-blur-xs"
    >
      <div className="bg-white rounded-2xl max-w-lg w-full border border-slate-200 shadow-xl overflow-hidden">
        <div className="bg-[#13519C] text-white p-5 flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <Building2 className="w-5 h-5" />
            <div>
              <h3 className="font-bold text-base font-afacad">
                Institutional Bulk License • Access Bank EFT
              </h3>
              <p className="text-xs text-blue-100">
                {currentUser?.schoolName || 'Westville High School'} (EMIS: {currentUser?.emisNumber || '500124892'})
              </p>
            </div>
          </div>
          <button type="button" onClick={onClose} className="p-1 rounded-lg text-white/80 hover:text-white cursor-pointer">
            <X className="w-5 h-5" />
          </button>
        </div>

        <form
          onSubmit={(e) => {
            e.preventDefault();
            e.stopPropagation();
            handleSubmitBulkPop(e);
          }}
          className="p-6 space-y-4"
        >
          <div className="bg-slate-50 border border-slate-200 rounded-xl p-4 text-xs space-y-2">
            <div className="flex items-center justify-between font-bold text-slate-800 pb-1 border-b border-slate-200">
              <span>Access Bank South Africa</span>
              <span className="font-mono text-[#13519C]">Account 410 882 9104</span>
            </div>
            <div className="grid grid-cols-2 gap-2 text-slate-600">
              <div>Beneficiary: <strong className="text-slate-800">Fundile Personal LMS</strong></div>
              <div>Branch Code: <strong className="font-mono text-slate-800">410506</strong></div>
              <div>License: <strong className="text-slate-800">Annual Bulk (Grades 7–12)</strong></div>
              <div>Amount: <strong className="font-mono text-emerald-700 font-bold">R45,000.00</strong></div>
            </div>
          </div>

          <div>
            <label className="block text-xs font-bold text-slate-700 mb-1">EFT Banking Reference</label>
            <input
              type="text"
              data-testid="input-school-pop-reference"
              value={bulkPopRef}
              onChange={(e) => setBulkPopRef(e.target.value)}
              placeholder="e.g. WHS-BULK-2026"
              className="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 text-xs font-mono font-semibold text-slate-900 bg-white"
              required
            />
          </div>

          <div>
            <label className="block text-xs font-bold text-slate-700 mb-1">
              Electronic Funds Transfer Receipt (POP)
            </label>
            <div className="border-2 border-dashed border-slate-200 rounded-xl p-4 text-center bg-slate-50/60">
              <UploadCloud className="w-7 h-7 text-[#13519C] mx-auto mb-1.5" />
              <input
                type="file"
                data-testid="input-school-pop-file"
                accept=".pdf,.png,.jpg,.jpeg"
                onChange={(e) => {
                  if (e.target.files?.[0]) setBulkPopFile(e.target.files[0]);
                }}
                className="block w-full text-xs text-slate-500 file:mr-3 file:py-1.5 file:px-3 file:rounded-lg file:border-0 file:text-xs file:font-semibold file:bg-blue-50 file:text-[#13519C] cursor-pointer"
              />
            </div>
          </div>

          <div className="pt-2 flex items-center justify-end space-x-2.5 border-t border-slate-100">
            <button
              type="button"
              onClick={onClose}
              className="px-4 py-2 rounded-xl text-xs font-semibold text-slate-600 hover:bg-slate-100 cursor-pointer"
            >
              Cancel
            </button>
            <button
              type="button"
              data-testid="btn-submit-school-pop"
              onClick={handleSubmitBulkPop}
              disabled={isSubmittingBulkPop}
              className="inline-flex items-center space-x-1.5 px-4 py-2.5 rounded-xl bg-[#13519C] hover:bg-[#0f3e77] text-white text-xs font-bold shadow-xs cursor-pointer disabled:opacity-50"
            >
              <FileCheck className="w-4 h-4" />
              <span>
                {isSubmittingBulkPop
                  ? 'Submitting to Clearance Desk...'
                  : 'Submit Institutional POP to Clearance Desk'}
              </span>
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

import React from 'react';
import {
  BookOpen,
  AlertTriangle,
  CheckCircle2,
  Filter,
  Check,
  Clock,
  Copy,
  UserPlus,
  Search,
  ChevronRight,
  GraduationCap,
  Download,
  X,
} from 'lucide-react';
import { getMasterPasskeys } from '../../../services/schoolEnrollmentService';

export function SchoolPacingPanel({
  selectedTerm,
  pacingGradeFilter,
  setPacingGradeFilter,
  pacingSubjectFilter,
  setPacingSubjectFilter,
  filteredPacingData,
  interventionRequested,
  setInspectingSubject,
  handleRequestRecoveryPlan,
}) {
  return (
    <section className="space-y-6">
      <div className="bg-white border border-slate-200/90 rounded-2xl p-5 shadow-xs">
        <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4 mb-5">
          <div>
            <h2 className="text-lg font-bold text-slate-900 font-afacad">
              Curriculum Pacing Heatmap — Term {selectedTerm}
            </h2>
            <p className="text-xs text-slate-500 mt-0.5">
              Live pacing tracker across Grades 7–12 benchmarked against South African National Curriculum term schedules.
            </p>
          </div>

          <div className="flex items-center space-x-3 text-xs">
            <span className="inline-flex items-center space-x-1.5 px-2.5 py-1 rounded-lg bg-emerald-50 text-emerald-700 border border-emerald-200">
              <span className="w-2 h-2 rounded-full bg-emerald-500" />
              <span>On Track</span>
            </span>
            <span className="inline-flex items-center space-x-1.5 px-2.5 py-1 rounded-lg bg-amber-50 text-amber-700 border border-amber-200">
              <span className="w-2 h-2 rounded-full bg-amber-500" />
              <span>1 Week Behind</span>
            </span>
            <span className="inline-flex items-center space-x-1.5 px-2.5 py-1 rounded-lg bg-blue-50 text-blue-700 border border-blue-200">
              <span className="w-2 h-2 rounded-full bg-blue-500" />
              <span>Completed</span>
            </span>
          </div>
        </div>

        <div className="flex flex-wrap items-center gap-3 pt-3 border-t border-slate-100">
          <div className="flex items-center space-x-2 text-xs text-slate-600">
            <Filter className="w-3.5 h-3.5 text-slate-400" />
            <span className="font-semibold">Grade:</span>
          </div>
          <div className="flex flex-wrap gap-1.5">
            {['all', '7', '8', '9', '10', '11', '12'].map((g) => (
              <button
                key={g}
                type="button"
                onClick={() => setPacingGradeFilter(g)}
                className={`min-h-[36px] px-3.5 py-1.5 rounded-lg text-xs font-semibold transition-colors cursor-pointer ${
                  pacingGradeFilter === g
                    ? 'bg-[#13519C] text-white shadow-xs'
                    : 'bg-slate-100 text-slate-600 hover:bg-slate-200'
                }`}
              >
                {g === 'all' ? 'All Grades (7–12)' : `Grade ${g}`}
              </button>
            ))}
          </div>

          <div className="h-4 w-px bg-slate-200 mx-1 hidden sm:block" />

          <div className="flex items-center space-x-2 text-xs text-slate-600">
            <span className="font-semibold">Subject:</span>
          </div>
          <select
            value={pacingSubjectFilter}
            onChange={(e) => setPacingSubjectFilter(e.target.value)}
            className="bg-slate-100 border border-slate-200 rounded-lg text-xs px-2.5 py-1 text-slate-700 focus:outline-none focus:ring-1 focus:ring-[#13519C]"
          >
            <option value="all">All Disciplines</option>
            <option value="Accounting">Accounting</option>
            <option value="Mathematics">Mathematics</option>
            <option value="Physical Sciences">Physical Sciences</option>
            <option value="Life Sciences">Life Sciences</option>
            <option value="Business Studies">Business Studies</option>
            <option value="EMS">EMS (Senior Phase)</option>
          </select>

          <div className="ml-auto text-xs text-slate-500">
            Showing <strong className="font-mono text-slate-800">{filteredPacingData.length}</strong> subject streams
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {filteredPacingData.map((item) => {
          const isBehind = item.status === 'behind';
          const isCompleted = item.status === 'completed';
          const hasIntervention = interventionRequested[item.id];

          return (
            <div
              key={item.id}
              className={`bg-white border rounded-2xl p-5 shadow-xs transition-all hover:shadow-md flex flex-col justify-between ${
                isBehind ? 'border-amber-300 ring-1 ring-amber-100' : 'border-slate-200/90'
              }`}
            >
              <div>
                <div className="flex items-center justify-between gap-2 mb-3">
                  <span className="inline-flex items-center px-2 py-0.5 rounded-md text-xs font-bold bg-slate-100 text-slate-800 font-mono">
                    GR {item.grade} • {item.subject}
                  </span>

                  {item.status === 'on_track' && (
                    <span className="inline-flex items-center space-x-1.5 px-2.5 py-0.5 rounded-full text-xs font-semibold bg-slate-100 text-slate-700 border border-slate-200/80">
                      <span className="w-1.5 h-1.5 rounded-full bg-emerald-500" />
                      <span>On Track</span>
                    </span>
                  )}

                  {isBehind && (
                    <span className="inline-flex items-center space-x-1 px-2.5 py-0.5 rounded-full text-xs font-semibold bg-amber-100 text-amber-800">
                      <AlertTriangle className="w-3 h-3 text-amber-600 mr-1" />
                      <span>1 Week Behind</span>
                    </span>
                  )}

                  {isCompleted && (
                    <span className="inline-flex items-center space-x-1 px-2.5 py-0.5 rounded-full text-xs font-semibold bg-blue-100 text-[#13519C]">
                      <CheckCircle2 className="w-3 h-3 text-[#13519C] mr-1" />
                      <span>Completed</span>
                    </span>
                  )}
                </div>

                <h3 className="text-base font-bold text-slate-900 font-afacad mb-0.5">
                  {item.subject} Grade {item.grade}
                </h3>
                <p className="text-xs text-slate-500 mb-3">
                  HOD / Lead: <span className="font-medium text-slate-700">{item.hod}</span> • {item.enrolledLearners} Learners
                </p>

                <div className="bg-slate-50 border border-slate-100 rounded-xl p-3 mb-4 space-y-2 text-xs">
                  <div>
                    <div className="text-[11px] font-semibold uppercase tracking-wider text-slate-400">
                      Active Topic (Week {item.currentWeek} of {item.totalWeeks})
                    </div>
                    <div className="font-semibold text-slate-800 truncate mt-0.5">
                      {item.currentTopic}
                    </div>
                  </div>

                  <div>
                    <div className="text-[11px] font-semibold uppercase tracking-wider text-slate-400">
                      Next Milestone
                    </div>
                    <div className="text-slate-600 truncate mt-0.5">{item.nextMilestone}</div>
                  </div>
                </div>

                <div className="space-y-2 mb-4">
                  <div>
                    <div className="flex justify-between text-xs text-slate-600 mb-1">
                      <span>Syllabus Covered</span>
                      <span className="font-mono font-semibold text-slate-800">{item.curriculumCovered}%</span>
                    </div>
                    <div className="w-full bg-slate-100 h-2 rounded-full overflow-hidden">
                      <div
                        className="bg-[#13519C] h-full rounded-full transition-all duration-500"
                        style={{ width: `${item.curriculumCovered}%` }}
                      />
                    </div>
                  </div>

                  <div>
                    <div className="flex justify-between text-xs text-slate-600 mb-1">
                      <span>Mastery Depth</span>
                      <span className={`font-mono font-semibold ${item.masteryDepth >= 65 ? 'text-emerald-600' : 'text-amber-600'}`}>
                        {item.masteryDepth}% (Target: &gt;= 65%)
                      </span>
                    </div>
                    <div className="w-full bg-slate-100 h-2 rounded-full overflow-hidden">
                      <div
                        className={`h-full rounded-full transition-all duration-500 ${
                          item.masteryDepth >= 65 ? 'bg-emerald-500' : 'bg-amber-500'
                        }`}
                        style={{ width: `${item.masteryDepth}%` }}
                      />
                    </div>
                  </div>
                </div>
              </div>

              <div className="pt-3 border-t border-slate-100 flex items-center justify-between gap-2">
                <button
                  type="button"
                  onClick={() => setInspectingSubject(item)}
                  className="inline-flex items-center space-x-1.5 text-xs font-semibold text-[#13519C] hover:text-[#0f3e77] min-h-[36px] px-3 py-1.5 rounded-lg hover:bg-blue-50 transition-colors cursor-pointer"
                >
                  <BookOpen className="w-3.5 h-3.5" />
                  <span>View Schedule</span>
                </button>

                {isBehind && (
                  <button
                    type="button"
                    onClick={() => handleRequestRecoveryPlan(item)}
                    disabled={hasIntervention}
                    className={`inline-flex items-center space-x-1.5 min-h-[36px] px-3 py-1.5 rounded-lg text-xs font-semibold transition-all ${
                      hasIntervention
                        ? 'bg-amber-100 text-amber-800 cursor-default'
                        : 'bg-amber-600 hover:bg-amber-700 text-white shadow-xs cursor-pointer'
                    }`}
                  >
                    {hasIntervention ? (
                      <>
                        <Check className="w-3 h-3" />
                        <span>Plan Requested</span>
                      </>
                    ) : (
                      <>
                        <Clock className="w-3 h-3" />
                        <span>Request Recovery Plan</span>
                      </>
                    )}
                  </button>
                )}
              </div>
            </div>
          );
        })}
      </div>
    </section>
  );
}

export function SchoolFacultyPanel({
  copiedInviteLink,
  handleCopyFacultyLink,
  setIsInviteModalOpen,
  facultySearch,
  setFacultySearch,
  facultyDeptFilter,
  setFacultyDeptFilter,
  filteredFaculty,
  showToast,
}) {
  return (
    <section className="space-y-6">
      <div className="bg-white border border-slate-200/90 rounded-2xl p-5 shadow-xs">
        <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4 mb-5">
          <div>
            <h2 className="text-lg font-bold text-slate-900 font-afacad">
              Teaching Staff &amp; Subject Allocations
            </h2>
            <p className="text-xs text-slate-500 mt-0.5">
              Manage active educators, subject allocations, class rosters, and learner mastery averages.
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-2.5">
            <div className="hidden sm:flex items-center space-x-1.5 bg-blue-50 border border-blue-200 px-3 py-1.5 rounded-xl text-xs font-semibold text-[#13519C]">
              <span className="text-slate-500 font-normal">Faculty Passcode:</span>
              <span className="font-mono font-bold">WHS-TEACH-2026</span>
            </div>

            <button
              type="button"
              onClick={handleCopyFacultyLink}
              className="inline-flex items-center space-x-1.5 bg-slate-100 hover:bg-slate-200 text-slate-700 px-3.5 py-2 rounded-xl text-xs font-semibold transition-colors cursor-pointer border border-slate-200"
            >
              {copiedInviteLink ? <Check className="w-4 h-4 text-emerald-600" /> : <Copy className="w-4 h-4" />}
              <span>{copiedInviteLink ? 'Invite Copied!' : 'Copy Faculty Invite'}</span>
            </button>

            <button
              type="button"
              onClick={() => setIsInviteModalOpen(true)}
              className="inline-flex items-center space-x-1.5 bg-[#13519C] hover:bg-[#0f3e77] text-white px-3.5 py-2 rounded-xl text-xs font-semibold shadow-xs transition-colors cursor-pointer"
            >
              <UserPlus className="w-4 h-4" />
              <span>+ Invite Educator</span>
            </button>
          </div>
        </div>

        <div className="flex flex-wrap items-center gap-3 pt-3 border-t border-slate-100">
          <div className="relative flex-1 min-w-[220px] max-w-sm">
            <Search className="w-3.5 h-3.5 text-slate-400 absolute left-3 top-2.5" />
            <input
              type="text"
              placeholder="Search by teacher, subject, or email..."
              value={facultySearch}
              onChange={(e) => setFacultySearch(e.target.value)}
              className="w-full bg-slate-100 border border-slate-200 rounded-xl text-xs pl-8 pr-3 py-2 text-slate-800 placeholder-slate-400 focus:outline-none focus:ring-1 focus:ring-[#13519C]"
            />
          </div>

          <div className="flex items-center space-x-2 text-xs text-slate-600">
            <Filter className="w-3.5 h-3.5 text-slate-400" />
            <span className="font-semibold">Department:</span>
          </div>
          <select
            value={facultyDeptFilter}
            onChange={(e) => setFacultyDeptFilter(e.target.value)}
            className="bg-slate-100 border border-slate-200 rounded-lg text-xs px-2.5 py-1.5 text-slate-700 focus:outline-none focus:ring-1 focus:ring-[#13519C]"
          >
            <option value="all">All Departments</option>
            <option value="Commerce">Commerce &amp; Management</option>
            <option value="STEM">STEM (Mathematics)</option>
            <option value="Sciences">Physical &amp; Life Sciences</option>
            <option value="Senior Phase EMS">Senior Phase EMS</option>
          </select>

          <div className="ml-auto text-xs text-slate-500">
            Showing <strong className="font-mono text-slate-800">{filteredFaculty.length}</strong> educators
          </div>
        </div>
      </div>

      <div className="bg-white border border-slate-200/90 rounded-2xl p-5 shadow-xs overflow-hidden">
        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs text-slate-600">
            <thead className="bg-slate-50 text-slate-700 uppercase font-semibold text-[11px] tracking-wider border-b border-slate-200">
              <tr>
                <th className="py-3.5 px-4">Educator / Staff</th>
                <th className="py-3.5 px-4">Subject &amp; Department</th>
                <th className="py-3.5 px-4">Grades</th>
                <th className="py-3.5 px-4">Allocated Classes</th>
                <th className="py-3.5 px-4">Learners</th>
                <th className="py-3.5 px-4">Class Mastery Avg</th>
                <th className="py-3.5 px-4">Pacing Status</th>
                <th className="py-3.5 px-4 text-right">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {filteredFaculty.map((member) => (
                <tr key={member.id} className="hover:bg-slate-50/80 transition-colors">
                  <td className="py-3.5 px-4">
                    <div className="flex items-center space-x-3">
                      <div className={`w-9 h-9 rounded-full ${member.avatarColor} text-white font-bold flex items-center justify-center text-xs shrink-0 shadow-xs`}>
                        {member.name.split(' ').map((n) => n[0]).join('').slice(0, 2)}
                      </div>
                      <div>
                        <div className="font-bold text-slate-900 text-sm font-afacad">{member.name}</div>
                        <div className="text-[11px] text-slate-400 font-mono">{member.email}</div>
                      </div>
                    </div>
                  </td>
                  <td className="py-3.5 px-4">
                    <div className="font-semibold text-slate-800">{member.subject}</div>
                    <div className="text-[11px] text-slate-400">{member.department}</div>
                  </td>
                  <td className="py-3.5 px-4 font-mono font-medium text-slate-700">{member.grades}</td>
                  <td className="py-3.5 px-4">
                    <div className="flex flex-wrap gap-1">
                      {member.activeClasses.map((cls, idx) => (
                        <span key={idx} className="px-2 py-0.5 rounded-md bg-slate-100 text-slate-700 font-mono text-[11px] border border-slate-200">
                          {cls}
                        </span>
                      ))}
                    </div>
                  </td>
                  <td className="py-3.5 px-4 font-mono font-semibold text-slate-800">{member.enrolledLearners}</td>
                  <td className="py-3.5 px-4">
                    <div className="flex items-center space-x-2">
                      <span className="font-mono font-bold text-slate-900">{member.classAverageMastery}%</span>
                      <span className="px-1.5 py-0.5 rounded-sm text-[10px] font-bold bg-cyan-50 text-[#0891B2] border border-cyan-200">
                        Lvl {member.capsLevel}
                      </span>
                    </div>
                  </td>
                  <td className="py-3.5 px-4">
                    <span
                      className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-[11px] font-semibold ${
                        member.pacingStatus.includes('Behind')
                          ? 'bg-amber-100 text-amber-800'
                          : member.pacingStatus.includes('Completed')
                          ? 'bg-blue-100 text-[#13519C]'
                          : 'bg-emerald-100 text-emerald-800'
                      }`}
                    >
                      {member.pacingStatus}
                    </span>
                  </td>
                  <td className="py-3.5 px-4 text-right">
                    <button
                      type="button"
                      onClick={() => showToast(`Curriculum pacing report opened for ${member.name}.`, 'info')}
                      className="inline-flex items-center space-x-1 text-xs font-semibold text-[#13519C] hover:text-[#0f3e77] px-2.5 py-1 rounded-lg hover:bg-blue-50 transition-colors cursor-pointer"
                    >
                      <span>Inspect</span>
                      <ChevronRight className="w-3.5 h-3.5" />
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        <div className="mt-8 pt-6 border-t border-slate-200">
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 mb-4">
            <div>
              <div className="flex items-center space-x-2">
                <GraduationCap className="w-5 h-5 text-[#13519C]" />
                <h3 className="text-base font-bold text-slate-900 font-afacad">
                  Grade 10 Institutional Master Passkeys &amp; Voucher Registry
                </h3>
              </div>
              <p className="text-xs text-slate-500 mt-0.5">
                Single-use grade passkeys generated for Grade 10 learners.
              </p>
            </div>
            <button
              type="button"
              onClick={() => showToast('Generated printable voucher sheet for Grade 10 class educators.', 'success')}
              className="inline-flex items-center space-x-1.5 px-3 py-1.5 rounded-xl bg-white border border-slate-200 text-slate-700 hover:bg-slate-50 text-xs font-semibold shadow-xs cursor-pointer self-start sm:self-auto"
            >
              <Download className="w-3.5 h-3.5 text-[#13519C]" />
              <span>Print Voucher Slips</span>
            </button>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-3">
            {getMasterPasskeys('sch_westville_high', 10).map((pass, idx) => (
              <div
                key={idx}
                className={`p-3 rounded-xl border flex items-center justify-between ${
                  pass.isClaimed
                    ? 'bg-emerald-50/70 border-emerald-200 text-emerald-900'
                    : 'bg-white border-slate-200 text-slate-800'
                }`}
              >
                <div>
                  <div className="font-mono font-bold text-xs tracking-wider">{pass.passkey}</div>
                  <div className="text-[10px] mt-0.5">
                    {pass.isClaimed ? (
                      <span className="font-semibold text-emerald-700">
                        Claimed by {pass.claimedBy || 'Learner'}
                      </span>
                    ) : (
                      <span className="text-slate-500">Unclaimed • Ready</span>
                    )}
                  </div>
                </div>
                <span
                  className={`px-2 py-0.5 rounded-full text-[10px] font-bold ${
                    pass.isClaimed ? 'bg-emerald-100 text-emerald-800' : 'bg-slate-100 text-slate-600'
                  }`}
                >
                  {pass.isClaimed ? 'Active ✓' : 'Available'}
                </span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}

export function InviteTeacherModal({
  isOpen,
  onClose,
  copiedInviteLink,
  handleCopyFacultyLink,
  inviteForm,
  setInviteForm,
  handleSubmitInvite,
}) {
  if (!isOpen) return null;
  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/50 backdrop-blur-xs">
      <div className="bg-white rounded-2xl max-w-lg w-full border border-slate-200 shadow-2xl p-6 relative">
        <button
          type="button"
          onClick={onClose}
          className="absolute top-4 right-4 text-slate-400 hover:text-slate-600 p-1 rounded-md"
        >
          <X className="w-5 h-5" />
        </button>

        <div className="flex items-center space-x-3 mb-4">
          <div className="w-10 h-10 rounded-xl bg-blue-100 text-[#13519C] flex items-center justify-center">
            <UserPlus className="w-5 h-5" />
          </div>
          <div>
            <h3 className="text-xl font-bold text-slate-900 font-afacad">Invite Faculty Educator</h3>
            <p className="text-xs text-slate-500">
              Onboard a teacher with verified institutional passcode access.
            </p>
          </div>
        </div>

        <div className="bg-slate-50 border border-slate-200 rounded-xl p-3.5 mb-5">
          <div className="text-xs font-semibold text-slate-700 mb-1.5 flex items-center justify-between">
            <span>Institutional Faculty Passcode:</span>
            <span className="text-[11px] text-emerald-600 font-medium">Bulk Prepaid License</span>
          </div>
          <div className="flex items-center space-x-2">
            <input
              type="text"
              readOnly
              value="WHS-TEACH-2026"
              className="w-full bg-white border border-slate-200 rounded-lg text-xs px-2.5 py-1.5 font-mono font-bold text-[#13519C] focus:outline-none"
            />
            <button
              type="button"
              onClick={handleCopyFacultyLink}
              className="bg-[#13519C] hover:bg-[#0f3e77] text-white px-3 py-1.5 rounded-lg text-xs font-semibold transition-colors flex items-center space-x-1 shrink-0 cursor-pointer"
            >
              {copiedInviteLink ? <Check className="w-3.5 h-3.5" /> : <Copy className="w-3.5 h-3.5" />}
              <span>{copiedInviteLink ? 'Copied' : 'Copy Faculty Invite'}</span>
            </button>
          </div>
        </div>

        <form onSubmit={handleSubmitInvite} className="space-y-4 text-xs">
          <div>
            <label className="block font-semibold text-slate-700 mb-1">Full Name &amp; Title *</label>
            <input
              type="text"
              required
              placeholder="e.g. Mrs. L. Mazibuko"
              value={inviteForm.name}
              onChange={(e) => setInviteForm({ ...inviteForm, name: e.target.value })}
              className="w-full bg-slate-50 border border-slate-200 rounded-xl px-3 py-2 text-slate-800"
            />
          </div>
          <div>
            <label className="block font-semibold text-slate-700 mb-1">Official Email Address *</label>
            <input
              type="email"
              required
              placeholder="l.mazibuko@fundile.school.za"
              value={inviteForm.email}
              onChange={(e) => setInviteForm({ ...inviteForm, email: e.target.value })}
              className="w-full bg-slate-50 border border-slate-200 rounded-xl px-3 py-2 text-slate-800"
            />
          </div>
          <div className="grid grid-cols-2 gap-3">
            <div>
              <label className="block font-semibold text-slate-700 mb-1">Department</label>
              <select
                value={inviteForm.department}
                onChange={(e) => setInviteForm({ ...inviteForm, department: e.target.value })}
                className="w-full bg-slate-50 border border-slate-200 rounded-xl px-2.5 py-2 text-slate-800"
              >
                <option value="Commerce">Commerce &amp; Management</option>
                <option value="STEM">STEM (Mathematics)</option>
                <option value="Sciences">Physical &amp; Life Sciences</option>
                <option value="Senior Phase EMS">Senior Phase EMS</option>
              </select>
            </div>
            <div>
              <label className="block font-semibold text-slate-700 mb-1">Primary Subject</label>
              <input
                type="text"
                required
                value={inviteForm.subject}
                onChange={(e) => setInviteForm({ ...inviteForm, subject: e.target.value })}
                className="w-full bg-slate-50 border border-slate-200 rounded-xl px-3 py-2 text-slate-800"
              />
            </div>
          </div>
          <div className="pt-3 flex items-center justify-end space-x-2.5">
            <button
              type="button"
              onClick={onClose}
              className="px-4 py-2 rounded-xl text-slate-600 hover:bg-slate-100 font-semibold cursor-pointer"
            >
              Cancel
            </button>
            <button
              type="submit"
              className="bg-[#13519C] hover:bg-[#0f3e77] text-white px-5 py-2 rounded-xl font-bold shadow-xs cursor-pointer"
            >
              Dispatch Invitation
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

export function AtpScheduleInspectorModal({ inspectingSubject, selectedTerm, onClose }) {
  if (!inspectingSubject) return null;
  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/50 backdrop-blur-xs">
      <div className="bg-white rounded-2xl max-w-2xl w-full border border-slate-200 shadow-2xl p-6 relative max-h-[85vh] overflow-y-auto">
        <button
          type="button"
          onClick={onClose}
          className="absolute top-4 right-4 text-slate-400 hover:text-slate-600 p-1 rounded-md"
        >
          <X className="w-5 h-5" />
        </button>

        <div className="flex items-center space-x-3 mb-4">
          <div className="w-10 h-10 rounded-xl bg-blue-100 text-[#13519C] flex items-center justify-center font-bold">
            <BookOpen className="w-5 h-5" />
          </div>
          <div>
            <h3 className="text-xl font-bold text-slate-900 font-afacad">
              Curriculum Schedule: {inspectingSubject.subject} Grade {inspectingSubject.grade}
            </h3>
            <p className="text-xs text-slate-500">
              HOD: <span className="font-semibold text-slate-700">{inspectingSubject.hod}</span> • Term {selectedTerm}
            </p>
          </div>
        </div>

        <div className="space-y-2 mb-6">
          {inspectingSubject.weeklyTopics.map((w) => (
            <div
              key={w.week}
              className="p-3 rounded-xl border border-slate-200 text-xs flex items-center justify-between"
            >
              <div className="flex items-center space-x-3">
                <span className="w-6 h-6 rounded-md bg-slate-100 text-slate-700 font-mono font-bold flex items-center justify-center text-[11px]">
                  W{w.week}
                </span>
                <span className="font-semibold text-slate-800">{w.topic}</span>
              </div>
              {w.mastery !== null && (
                <span className="font-mono font-bold text-emerald-700">{w.mastery}%</span>
              )}
            </div>
          ))}
        </div>

        <div className="flex justify-end">
          <button
            type="button"
            onClick={onClose}
            className="bg-slate-100 hover:bg-slate-200 text-slate-700 px-4 py-2 rounded-xl text-xs font-bold cursor-pointer"
          >
            Close Inspector
          </button>
        </div>
      </div>
    </div>
  );
}

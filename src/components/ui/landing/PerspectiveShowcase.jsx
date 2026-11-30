import React, { useState } from 'react';

const ROLE_TABS = [
  { id: 'learners', label: 'Students (Gr 7–12)' },
  { id: 'parents', label: 'Parents & Guardians' },
  { id: 'teachers', label: 'Teachers' },
  { id: 'schools', label: 'School Admins & Principals' },
];

const HOUSEHOLD_CHILDREN = {
  phindile: {
    firstName: 'Phindile',
    fullName: 'Phindile Mncube',
    gradeLabel: 'Gr 10',
    summaryLine: 'Maths 86% · Accounting 84%',
    questionsText: '42 exam-standard questions',
    subjectsText: 'Mathematics & Accounting',
    gapCaught: 'Gap Caught (Tue): Confused 15/100 exclusive vs 15/115 inclusive VAT formula.',
    gapRepaired:
      'Gap Repaired (Wed): Passed 5-min Focus Fix with 100% accuracy. Now at 84% (Level 7).',
    teacherNotice: 'Teacher Notice: Accounting Test · Fri',
  },
  sipho: {
    firstName: 'Sipho',
    fullName: 'Sipho Mncube',
    gradeLabel: 'Gr 8',
    summaryLine: 'Maths 81% · Natural Sci 78%',
    questionsText: '35 practice questions',
    subjectsText: 'Mathematics & Natural Sciences',
    gapCaught: 'Gap Caught (Mon): Sign inversion when expanding negative brackets.',
    gapRepaired:
      'Gap Repaired (Thu): Completed 5-min Focus Fix and moved up to 81% (Level 7).',
    teacherNotice: 'Teacher Notice: Algebra Checkpoint · Wed',
  },
};

export default function PerspectiveShowcase({
  activePerspective = 'learners',
  onSelectPerspective,
  onGetStarted,
}) {
  const [internalRole, setInternalRole] = useState('learners');
  const [selectedChild, setSelectedChild] = useState('phindile');
  const [ackedChildren, setAckedChildren] = useState({});
  const [teacherSubTab, setTeacherSubTab] = useState('heatmap');
  const [drillDispatched, setDrillDispatched] = useState(false);
  const [csvExported, setCsvExported] = useState(false);

  const normalizedProp =
    activePerspective === 'students' ? 'learners' : activePerspective || internalRole;
  const currentRole = onSelectPerspective ? normalizedProp : internalRole;

  const handleSelectRole = (roleId) => {
    setInternalRole(roleId);
    if (onSelectPerspective) {
      onSelectPerspective(roleId);
    }
  };

  const childData = HOUSEHOLD_CHILDREN[selectedChild] || HOUSEHOLD_CHILDREN.phindile;
  const isChildAcked = Boolean(ackedChildren[selectedChild]);

  return (
    <div data-testid="perspective-showcase" className="max-w-6xl mx-auto">
      {/* Header */}
      <div className="text-center max-w-3xl mx-auto">
        <p className="text-xs sm:text-sm font-bold uppercase tracking-[0.18em] text-[#155EEF]">
          Built for Every Role in Education
        </p>
        <h2
          style={{ fontFamily: 'Afacad, sans-serif' }}
          className="mt-3 text-4xl sm:text-5xl font-bold text-[#061B3A] tracking-tight leading-[1.08]"
        >
          Built around the learner.
          <br />
          <span className="text-brand-gradient">Clear for everyone around them.</span>
        </h2>
        <p className="mt-3 text-sm sm:text-base text-[#476082]">
          Select your role below to see the exact interface and workflow Fundile delivers to you.
        </p>
      </div>

      {/* 4-Role Segmented Switcher */}
      <div className="mt-9 flex flex-wrap items-center justify-center gap-2.5">
        {ROLE_TABS.map((tab) => {
          const isActive = currentRole === tab.id;
          return (
            <button
              key={tab.id}
              type="button"
              data-testid={`role-tab-${tab.id}`}
              onClick={() => handleSelectRole(tab.id)}
              className={`px-5 py-2.5 rounded-full text-xs sm:text-sm font-bold transition cursor-pointer ${
                isActive
                  ? 'btn-luminous-blue text-white'
                  : 'bg-[#EEF5FF] text-[#061B3A] border border-[#CFE2FF] hover:border-[#155EEF]'
              }`}
            >
              {tab.label}
            </button>
          );
        })}
      </div>

      {/* Role Panels Container */}
      <div className="mt-8 rounded-[30px] card-white-pop p-6 sm:p-10">
        {/* ROLE 1: STUDENTS */}
        {currentRole === 'learners' && (
          <div
            data-testid="role-panel-learners"
            className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center"
          >
            <div className="lg:col-span-5 space-y-4">
              <span className="inline-block px-3.5 py-1 rounded-full text-xs font-bold bg-[#FFF4E5] text-[#FF7A00] border border-[#FFD699]">
                For High-School Learners · Grades 7–12
              </span>
              <h3
                style={{ fontFamily: 'Afacad, sans-serif' }}
                className="text-3xl sm:text-4xl font-bold text-[#061B3A] leading-tight"
              >
                Own your mastery path—never be surprised by an exam again.
              </h3>
              <p className="text-sm sm:text-base text-[#243B5A] leading-relaxed">
                Start each topic with a quick diagnostic baseline, build confidence with guided
                Socratic hints, and unlock timed exam papers once you cross 80% mastery.
              </p>
              <ul className="space-y-2.5 text-sm text-[#243B5A] pt-2">
                <li className="flex items-start gap-2.5">
                  <span className="text-[#FF7A00] font-extrabold">✓</span>
                  <span>Fresh, exam-standard question numbers generated every session</span>
                </li>
                <li className="flex items-start gap-2.5">
                  <span className="text-[#155EEF] font-extrabold">✓</span>
                  <span>
                    Fair step-by-step method marks{' '}
                    <strong className="font-mono text-xs">[M]</strong> &amp; consequential accuracy{' '}
                    <strong className="font-mono text-xs">[CA]</strong>
                  </span>
                </li>
                <li className="flex items-start gap-2.5">
                  <span className="text-[#FF7A00] font-extrabold">✓</span>
                  <span>Targeted 5-minute Focus Fixes isolate and repair exact weak spots</span>
                </li>
              </ul>
            </div>

            <div className="lg:col-span-7">
              <div className="rounded-2xl card-ice-luminous p-5 space-y-4">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <div>
                    <div className="text-[11px] font-extrabold uppercase tracking-wider text-[#155EEF]">
                      My Personal LMS Desk · Synced Offline &amp; Online
                    </div>
                    <div
                      style={{ fontFamily: 'Afacad, sans-serif' }}
                      className="text-xl font-bold text-[#061B3A]"
                    >
                      Phindile Mncube · Grade 10
                    </div>
                  </div>
                  <span className="px-3 py-1 rounded-full text-xs font-bold bg-emerald-50 text-emerald-700 border border-emerald-200 shadow-2xs">
                    Exam Mode Unlocked
                  </span>
                </div>

                <div className="space-y-3">
                  <div className="bg-white rounded-xl p-3.5 border border-[#D6E6FF] shadow-2xs">
                    <div className="flex justify-between text-xs font-bold mb-1.5">
                      <span className="text-[#155EEF]">Mathematics · Quadratic Equations</span>
                      <span className="font-mono text-[#061B3A]">86% · Level 7</span>
                    </div>
                    <div className="h-2 rounded-full bg-[#EEF5FF] overflow-hidden">
                      <div
                        className="h-full rounded-full bg-gradient-to-r from-[#155EEF] to-[#38BDF8]"
                        style={{ width: '86%' }}
                      />
                    </div>
                  </div>

                  <div className="bg-white rounded-xl p-3.5 border border-[#D6E6FF] shadow-2xs">
                    <div className="flex justify-between text-xs font-bold mb-1.5">
                      <span className="text-emerald-700">Accounting · General Ledger &amp; VAT</span>
                      <span className="font-mono text-[#061B3A]">84% · Level 7</span>
                    </div>
                    <div className="h-2 rounded-full bg-[#EEF5FF] overflow-hidden">
                      <div
                        className="h-full rounded-full bg-gradient-to-r from-[#059669] to-[#34D399]"
                        style={{ width: '84%' }}
                      />
                    </div>
                  </div>

                  <div className="bg-white rounded-xl p-3.5 border border-[#D6E6FF] shadow-2xs">
                    <div className="flex justify-between text-xs font-bold mb-1.5">
                      <span className="text-[#0369A1]">Physical Sciences · Galvanic Cells</span>
                      <span className="font-mono text-[#FF7A00]">74% · +12% this week</span>
                    </div>
                    <div className="h-2 rounded-full bg-[#EEF5FF] overflow-hidden">
                      <div
                        className="h-full rounded-full bg-gradient-to-r from-[#0284C7] to-[#38BDF8]"
                        style={{ width: '74%' }}
                      />
                    </div>
                  </div>
                </div>

                <div className="rounded-xl bg-white border border-[#FFD699] px-4 py-3 flex items-center justify-between gap-3 shadow-2xs">
                  <div>
                    <div className="text-xs font-bold text-[#061B3A]">5-Minute Focus Fix Queued</div>
                    <div className="text-[11px] text-[#476082]">
                      3 targeted questions on Salt Bridge ion migration
                    </div>
                  </div>
                  <button
                    type="button"
                    onClick={onGetStarted}
                    className="px-4 py-1.5 rounded-full btn-luminous-orange text-white text-xs font-bold shrink-0 cursor-pointer transition"
                  >
                    Start Fix →
                  </button>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* ROLE 2: PARENTS & GUARDIANS (POPIA-Safe In-App Parent Academic Inbox) */}
        {currentRole === 'parents' && (
          <div
            data-testid="role-panel-parents"
            className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center"
          >
            <div className="lg:col-span-5 space-y-4">
              <span className="inline-block px-3 py-1 rounded-full text-xs font-bold bg-[#FFF6EB] text-[#FF9100]">
                For Parents &amp; Guardians
              </span>
              <h3
                style={{ fontFamily: 'Afacad, sans-serif' }}
                className="text-3xl sm:text-4xl font-bold text-[#0B2E5A] leading-tight"
              >
                Weekly peace of mind—without R250/hr tutoring bills.
              </h3>
              <p className="text-sm sm:text-base text-slate-600 leading-relaxed">
                Never wait until end-of-term report cards to discover a struggle. Link multiple
                children under one guardian account and receive structured In-App Academic Pulse
                summaries and teacher notices right inside your Parent Inbox.
              </p>
              <ul className="space-y-2.5 text-sm text-slate-700 pt-2">
                <li className="flex items-start gap-2.5">
                  <span className="text-[#13519C] font-bold">✓</span>
                  <span>
                    POPIA-safe In-App Parent Inbox with automated weekly Academic Pulses &amp;
                    teacher notices
                  </span>
                </li>
                <li className="flex items-start gap-2.5">
                  <span className="text-[#FF9100] font-bold">✓</span>
                  <span>
                    Host multiple siblings (Grades 7–12) under one single household guardian cockpit
                  </span>
                </li>
                <li className="flex items-start gap-2.5">
                  <span className="text-[#13519C] font-bold">✓</span>
                  <span>
                    1-tap encouragement &amp; acknowledgement receipts synced cleanly with teachers
                  </span>
                </li>
              </ul>
            </div>

            <div className="lg:col-span-7 grid grid-cols-1 sm:grid-cols-12 gap-5 items-center">
              <div className="sm:col-span-5 space-y-3">
                <div className="text-[11px] font-bold uppercase tracking-wider text-slate-400">
                  Household Switcher
                </div>
                {['phindile', 'sipho'].map((cid) => {
                  const c = HOUSEHOLD_CHILDREN[cid];
                  const active = selectedChild === cid;
                  return (
                    <button
                      key={cid}
                      type="button"
                      data-testid={`landing-child-btn-${cid}`}
                      onClick={() => setSelectedChild(cid)}
                      className={`w-full text-left p-3.5 rounded-2xl transition cursor-pointer ${
                        active
                          ? 'border-2 border-[#13519C] bg-[#F4F8FD]'
                          : 'border border-slate-200 bg-white hover:border-[#13519C]/40'
                      }`}
                    >
                      <div className="flex items-center justify-between">
                        <span className="text-sm font-bold text-[#0B2E5A]">{c.fullName}</span>
                        <span
                          className={`px-2 py-0.5 rounded-full text-[10px] font-bold ${
                            active
                              ? 'bg-[#13519C] text-white'
                              : 'bg-slate-100 text-slate-600'
                          }`}
                        >
                          {c.gradeLabel}
                        </span>
                      </div>
                      <div className="text-xs text-slate-500 mt-1">{c.summaryLine}</div>
                    </button>
                  );
                })}

                <div className="rounded-2xl border border-slate-200 bg-white p-3.5 text-xs">
                  <div className="flex justify-between font-bold text-[#0B2E5A] mb-2">
                    <span>Weekly Mobile Data</span>
                    <span className="text-emerald-600">99% Less Data</span>
                  </div>
                  <div className="space-y-2 text-[11px]">
                    <div>
                      <div className="flex justify-between text-slate-600 mb-0.5">
                        <span>Fundile Personal LMS</span>
                        <span className="font-mono font-bold text-[#13519C]">1.4 MB</span>
                      </div>
                      <div className="h-1.5 rounded-full bg-slate-100">
                        <div className="h-full rounded-full bg-[#13519C]" style={{ width: '3%' }} />
                      </div>
                    </div>
                    <div>
                      <div className="flex justify-between text-slate-400 mb-0.5">
                        <span>1 hr Video Portal</span>
                        <span className="font-mono">450 MB</span>
                      </div>
                      <div className="h-1.5 rounded-full bg-slate-100">
                        <div className="h-full rounded-full bg-slate-300" style={{ width: '100%' }} />
                      </div>
                    </div>
                  </div>
                </div>
              </div>

              <div className="sm:col-span-7">
                <div className="rounded-2xl card-ice-luminous overflow-hidden">
                  <div className="bg-white border-b border-[#CFE2FF] px-4 py-3 flex items-center justify-between">
                    <div className="flex items-center gap-2">
                      <span className="w-7 h-7 rounded-lg bg-[#EEF5FF] text-[#155EEF] flex items-center justify-center text-xs font-bold">
                        🔔
                      </span>
                      <div>
                        <div className="text-xs font-bold text-[#061B3A]">Parent Academic Inbox</div>
                        <div className="text-[10px] text-[#476082]">
                          In-App Guardian Cockpit · POPIA Protected
                        </div>
                      </div>
                    </div>
                    <span className="text-[10px] font-bold bg-[#FFF4E5] text-[#FF7A00] border border-[#FFD699] px-2.5 py-0.5 rounded-full">
                      2 New Pulses
                    </span>
                  </div>
                  <div className="p-4 space-y-3">
                    <div className="rounded-xl bg-white border border-[#D6E6FF] p-4 shadow-2xs text-xs text-[#243B5A] space-y-2 leading-relaxed">
                      <div className="flex items-center justify-between gap-2">
                        <p className="font-bold text-[#061B3A]">
                          Weekly Academic Pulse · {childData.fullName} ({childData.gradeLabel})
                        </p>
                        <span className="text-[10px] font-mono text-[#476082]">Sun 18:00</span>
                      </div>
                      <p>
                        Completed <strong>{childData.questionsText}</strong> this week across{' '}
                        {childData.subjectsText}.
                      </p>
                      <p className="text-[#FF7A00] font-semibold">{childData.gapCaught}</p>
                      <p className="text-emerald-700 font-semibold">{childData.gapRepaired}</p>
                      <div className="pt-2.5 border-t border-[#EEF5FF] flex flex-wrap items-center justify-between gap-2">
                        <span className="text-[11px] text-[#155EEF] font-semibold">
                          {childData.teacherNotice}
                        </span>
                        <button
                          type="button"
                          data-testid="btn-landing-ack-pulse"
                          onClick={() =>
                            setAckedChildren((prev) => ({ ...prev, [selectedChild]: true }))
                          }
                          className={`px-3 py-1.5 rounded-full text-white text-[11px] font-bold transition cursor-pointer ${
                            isChildAcked
                              ? 'bg-emerald-600'
                              : 'btn-luminous-blue'
                          }`}
                        >
                          {isChildAcked
                            ? `✓ Encouragement Sent to ${childData.firstName}`
                            : '✓ Acknowledge & Encourage'}
                        </button>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* ROLE 3: TEACHERS */}
        {currentRole === 'teachers' && (
          <div
            data-testid="role-panel-teachers"
            className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center"
          >
            <div className="lg:col-span-5 space-y-4">
              <span className="inline-block px-3 py-1 rounded-full text-xs font-bold bg-[#F4F8FD] text-[#13519C]">
                For Classroom Teachers
              </span>
              <h3
                style={{ fontFamily: 'Afacad, sans-serif' }}
                className="text-3xl sm:text-4xl font-bold text-[#0B2E5A] leading-tight"
              >
                Reclaim your evenings. Spot shared class errors in seconds.
              </h3>
              <p className="text-sm sm:text-base text-slate-600 leading-relaxed">
                Generate curriculum-aligned test papers with full step-by-step marking memorandums
                in 3 clicks, and see which exact procedural mistake your class shares before exam
                week.
              </p>
              <ul className="space-y-2.5 text-sm text-slate-700 pt-2">
                <li className="flex items-start gap-2.5">
                  <span className="text-[#FF9100] font-bold">✓</span>
                  <span>3-click printable test &amp; step-by-step memorandum authoring</span>
                </li>
                <li className="flex items-start gap-2.5">
                  <span className="text-[#13519C] font-bold">✓</span>
                  <span>Live class misconception heatmap across every question step</span>
                </li>
                <li className="flex items-start gap-2.5">
                  <span className="text-[#FF9100] font-bold">✓</span>
                  <span>
                    1-click targeted remediation &amp; structured In-App Parent Notices
                  </span>
                </li>
              </ul>
            </div>

            <div className="lg:col-span-7">
              <div className="rounded-2xl border border-slate-200 bg-[#FAFBFD] overflow-hidden">
                <div className="px-5 py-3 bg-white border-b border-slate-200/80 flex flex-wrap items-center justify-between gap-2">
                  <div className="text-xs font-bold text-[#0B2E5A]">
                    Teacher Cockpit · Grade 10A Accounting (28 Learners)
                  </div>
                  <div className="inline-flex p-0.5 rounded-lg bg-slate-100 text-[11px] font-bold">
                    <button
                      type="button"
                      onClick={() => setTeacherSubTab('heatmap')}
                      className={`px-3 py-1 rounded-md cursor-pointer transition ${
                        teacherSubTab === 'heatmap'
                          ? 'bg-[#13519C] text-white'
                          : 'text-slate-600 hover:text-[#13519C]'
                      }`}
                    >
                      Class Heatmap
                    </button>
                    <button
                      type="button"
                      onClick={() => setTeacherSubTab('memo')}
                      className={`px-3 py-1 rounded-md cursor-pointer transition ${
                        teacherSubTab === 'memo'
                          ? 'bg-[#13519C] text-white'
                          : 'text-slate-600 hover:text-[#13519C]'
                      }`}
                    >
                      Test &amp; Step Memo
                    </button>
                  </div>
                </div>

                {teacherSubTab === 'heatmap' ? (
                  <div className="p-5 space-y-4">
                    <div className="rounded-xl bg-amber-50/80 border border-amber-200 p-4">
                      <div className="flex items-center justify-between text-xs font-bold text-amber-900 mb-1">
                        <span>Shared Class Misconception Detected</span>
                        <span className="font-mono">16 / 28 learners (57%)</span>
                      </div>
                      <p className="text-xs sm:text-sm text-amber-950 leading-relaxed">
                        Learners debited <strong>Drawings</strong> of trading stock at{' '}
                        <strong>Selling Price (R1,150)</strong> instead of{' '}
                        <strong>Cost Price (R850)</strong> in the General Journal.
                      </p>
                      <div className="mt-3 pt-3 border-t border-amber-200/70 flex flex-wrap items-center justify-between gap-2">
                        <span className="text-[11px] font-medium text-amber-900">
                          Ready: 5-Min Cost vs. Selling Price Remediation Drill
                        </span>
                        <button
                          type="button"
                          data-testid="btn-landing-dispatch-drill"
                          onClick={() => setDrillDispatched(true)}
                          className={`px-3.5 py-1.5 rounded-full text-white text-xs font-bold transition cursor-pointer ${
                            drillDispatched
                              ? 'bg-emerald-600'
                              : 'bg-[#FF9100] hover:brightness-95'
                          }`}
                        >
                          {drillDispatched
                            ? '✓ Dispatched to 16 Learners'
                            : 'Dispatch to 16 Learners →'}
                        </button>
                      </div>
                    </div>

                    <div className="grid grid-cols-3 gap-2.5 text-center text-xs">
                      <div className="rounded-xl bg-white border border-slate-200 p-3">
                        <div
                          style={{ fontFamily: 'Afacad, sans-serif' }}
                          className="text-2xl font-bold text-emerald-600"
                        >
                          92%
                        </div>
                        <div className="text-[11px] text-slate-500">Bank Debit Entry</div>
                      </div>
                      <div className="rounded-xl bg-white border border-slate-200 p-3">
                        <div
                          style={{ fontFamily: 'Afacad, sans-serif' }}
                          className="text-2xl font-bold text-amber-600"
                        >
                          43%
                        </div>
                        <div className="text-[11px] text-slate-500">Drawings at Cost</div>
                      </div>
                      <div className="rounded-xl bg-white border border-slate-200 p-3">
                        <div
                          style={{ fontFamily: 'Afacad, sans-serif' }}
                          className="text-2xl font-bold text-[#13519C]"
                        >
                          84%
                        </div>
                        <div className="text-[11px] text-slate-500">Bad Debts Write-Off</div>
                      </div>
                    </div>
                  </div>
                ) : (
                  <div className="p-5 space-y-3">
                    <div className="flex items-center justify-between text-xs">
                      <span className="font-bold text-[#13519C]">
                        Generated Assessment · 45 Mins · 30 Marks
                      </span>
                      <span className="px-2 py-0.5 rounded bg-emerald-50 text-emerald-700 font-bold">
                        PDF + Memo Ready
                      </span>
                    </div>
                    <div className="space-y-2 font-mono text-xs">
                      <div className="p-3 rounded-xl bg-white border border-slate-200 flex justify-between">
                        <span>Bank debited with 40c in the Rand (R640)</span>
                        <span className="text-[#13519C] font-bold">✓ 2M</span>
                      </div>
                      <div className="p-3 rounded-xl bg-white border border-slate-200 flex justify-between">
                        <span>Bad Debts debited with irrecoverable 60% (R960)</span>
                        <span className="text-[#13519C] font-bold">✓ 2M</span>
                      </div>
                      <div className="p-3 rounded-xl bg-white border border-slate-200 flex justify-between">
                        <span>Drawings debited at cost price R850 (not selling price)</span>
                        <span className="text-[#FF9100] font-bold">✓ 2M · 1CA</span>
                      </div>
                    </div>
                  </div>
                )}
              </div>
            </div>
          </div>
        )}

        {/* ROLE 4: SCHOOL ADMINS & PRINCIPALS */}
        {currentRole === 'schools' && (
          <div
            data-testid="role-panel-schools"
            className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center"
          >
            <div className="lg:col-span-5 space-y-4">
              <span className="inline-block px-3 py-1 rounded-full text-xs font-bold bg-[#F4F8FD] text-[#13519C]">
                For School Admins, HODs &amp; Principals
              </span>
              <h3
                style={{ fontFamily: 'Afacad, sans-serif' }}
                className="text-3xl sm:text-4xl font-bold text-[#0B2E5A] leading-tight"
              >
                Real-time syllabus certainty across every grade and class.
              </h3>
              <p className="text-sm sm:text-base text-slate-600 leading-relaxed">
                Track curriculum coverage across class sections before term assessments begin,
                onboard entire grades with bulk passkeys, broadcast POPIA-safe parent notices, and
                export official administration mark ledgers in one click.
              </p>
              <ul className="space-y-2.5 text-sm text-slate-700 pt-2">
                <li className="flex items-start gap-2.5">
                  <span className="text-[#13519C] font-bold">✓</span>
                  <span>Live cross-class syllabus pacing tracker with lagging-topic alerts</span>
                </li>
                <li className="flex items-start gap-2.5">
                  <span className="text-[#FF9100] font-bold">✓</span>
                  <span>
                    Faculty passcodes, learner master passkeys &amp; SGB-ready invoicing
                  </span>
                </li>
                <li className="flex items-start gap-2.5">
                  <span className="text-[#13519C] font-bold">✓</span>
                  <span>
                    1-click official CSV mark ledger export &amp; POPIA Section 35 compliance
                  </span>
                </li>
              </ul>
            </div>

            <div className="lg:col-span-7">
              <div className="rounded-2xl border border-slate-200 bg-[#FAFBFD] p-5 space-y-4">
                <div className="flex flex-wrap items-center justify-between gap-2 pb-3 border-b border-slate-200/80">
                  <div>
                    <div className="text-[11px] font-bold uppercase tracking-wider text-[#13519C]">
                      Institutional Console · Grade 10 Department
                    </div>
                    <div className="text-sm font-bold text-[#0B2E5A]">
                      360 Enrolled Learners · 91% Overall Syllabus Pacing
                    </div>
                  </div>
                  <span className="font-mono text-[11px] px-2.5 py-1 rounded-lg bg-white border border-slate-200 text-slate-600">
                    Passcode: WHS-TEACH-2026
                  </span>
                </div>

                <div className="space-y-2.5 text-xs">
                  <div className="p-3 rounded-xl bg-white border border-slate-200 flex items-center justify-between">
                    <div>
                      <span className="font-bold text-[#0B2E5A]">Grade 10A (Mrs. Khumalo)</span>{' '}
                      <span className="text-slate-400 ml-1.5">34 learners</span>
                    </div>
                    <span className="px-2.5 py-0.5 rounded-full bg-emerald-50 text-emerald-700 font-bold border border-emerald-200">
                      94% · On Track
                    </span>
                  </div>
                  <div className="p-3 rounded-xl bg-amber-50/70 border border-amber-200 flex items-center justify-between">
                    <div>
                      <span className="font-bold text-[#0B2E5A]">Grade 10B (Mr. Dlamini)</span>{' '}
                      <span className="text-slate-500 ml-1.5">36 learners</span>
                    </div>
                    <span className="px-2.5 py-0.5 rounded-full bg-amber-100 text-amber-900 font-bold">
                      78% · Bank Recon Lagging
                    </span>
                  </div>
                  <div className="p-3 rounded-xl bg-white border border-slate-200 flex items-center justify-between">
                    <div>
                      <span className="font-bold text-[#0B2E5A]">Grade 10C (Ms. Ndlovu)</span>{' '}
                      <span className="text-slate-400 ml-1.5">35 learners</span>
                    </div>
                    <span className="px-2.5 py-0.5 rounded-full bg-emerald-50 text-emerald-700 font-bold border border-emerald-200">
                      91% · On Track
                    </span>
                  </div>
                </div>

                <div className="flex flex-wrap items-center justify-between gap-3 pt-1">
                  <span className="text-[11px] text-slate-500">
                    All term marks aggregated &amp; verified automatically
                  </span>
                  <button
                    type="button"
                    data-testid="btn-landing-export-csv"
                    onClick={() => setCsvExported(true)}
                    className={`px-4 py-2 rounded-full text-white text-xs font-bold transition cursor-pointer ${
                      csvExported ? 'bg-emerald-600' : 'bg-[#13519C] hover:bg-[#0B2E5A]'
                    }`}
                  >
                    {csvExported
                      ? '✓ Grade10_Mark_Ledger.csv Ready'
                      : 'Export Official CSV Mark Ledger'}
                  </button>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

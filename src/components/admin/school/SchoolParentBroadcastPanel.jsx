import React, { useState, useEffect } from 'react';
import { Bell, Send, CheckCircle2, ShieldCheck, Users } from 'lucide-react';
import {
  dispatchSchoolParentBroadcast,
  getDispatchedNoticesHistory,
} from '../../../services/parentPulseService';

const BROADCAST_PRESETS = [
  {
    id: 'pacing_update',
    category: 'Term Pacing Update',
    title: 'Term Academic Pacing & Home Revision Readiness',
    body: 'Curriculum pacing across scheduled topics is on track. Learners have full access to practice papers, step-by-step memorandums, and downloadable 30-day Offline Study Packs.',
  },
  {
    id: 'assessment_timetable',
    category: 'Assessment Timetable',
    title: 'Controlled Assessment Schedule & Preparation Window',
    body: 'Upcoming controlled assessments begin next week. Encourage your child to complete 15 minutes of targeted practice on their Fundile Desk.',
  },
  {
    id: 'revision_clinic',
    category: 'Departmental Support',
    title: 'Targeted 5-Minute Focus Fixes Unlocked Across Subjects',
    body: 'Subject heads have unlocked targeted 5-minute Focus Fixes on high-weight exam topics. Check your Weekly Academic Pulse every Sunday at 18:00.',
  },
];

export default function SchoolParentBroadcastPanel({
  db = null,
  currentUser,
  schoolName = 'Westville High School',
  onBroadcastSuccess,
}) {
  const [selectedPresetId, setSelectedPresetId] = useState('pacing_update');
  const [targetGrade, setTargetGrade] = useState('all');
  const [title, setTitle] = useState(BROADCAST_PRESETS[0].title);
  const [body, setBody] = useState(BROADCAST_PRESETS[0].body);
  const [isSending, setIsSending] = useState(false);
  const [history, setHistory] = useState([]);

  useEffect(() => {
    setHistory(getDispatchedNoticesHistory());
  }, []);

  const handleSelectPreset = (preset) => {
    setSelectedPresetId(preset.id);
    setTitle(`${schoolName} • ${preset.title}`);
    setBody(preset.body);
  };

  const estimatedGuardians = targetGrade === 'all' ? 330 : 58;

  const handleSend = async (e) => {
    e.preventDefault();
    setIsSending(true);
    try {
      const preset = BROADCAST_PRESETS.find((p) => p.id === selectedPresetId) || BROADCAST_PRESETS[0];
      const record = await dispatchSchoolParentBroadcast(db, {
        senderId: currentUser?.uid || 'school_admin',
        senderName: currentUser?.name || `${schoolName} Principal`,
        schoolId: currentUser?.schoolId || 'sch_westville_high',
        schoolName,
        targetGrade,
        category: `School • ${preset.category}`,
        title,
        body,
        recipientGuardians: estimatedGuardians,
      });
      setHistory((prev) => [record, ...prev]);
      if (onBroadcastSuccess) {
        onBroadcastSuccess(record);
      }
    } finally {
      setIsSending(false);
    }
  };

  return (
    <section data-testid="panel-school-parent-broadcast" className="space-y-6">
      <div className="bg-white border border-slate-200/90 rounded-2xl p-6 shadow-xs">
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 pb-5 border-b border-slate-100">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-xl bg-[#13519C]/10 text-[#13519C] flex items-center justify-center">
              <Bell className="w-5 h-5" />
            </div>
            <div>
              <h2 className="text-lg sm:text-xl font-bold text-slate-900 font-afacad">
                School-Wide In-App Parent Broadcasts &amp; Acknowledgements
              </h2>
              <p className="text-xs text-slate-500">
                Deliver POPIA-safe structured academic notices directly to linked Guardian Inboxes with zero messaging fees.
              </p>
            </div>
          </div>
          <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-emerald-50 text-emerald-700 border border-emerald-200 text-xs font-bold self-start md:self-auto">
            <ShieldCheck className="w-3.5 h-3.5" />
            POPIA Sec 35 Protected
          </span>
        </div>

        <form onSubmit={handleSend} className="pt-5 space-y-4 text-xs">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
            {BROADCAST_PRESETS.map((preset) => (
              <button
                key={preset.id}
                type="button"
                onClick={() => handleSelectPreset(preset)}
                className={`p-3.5 rounded-xl border text-left transition cursor-pointer ${
                  selectedPresetId === preset.id
                    ? 'border-[#13519C] bg-blue-50/70 text-[#13519C] ring-1 ring-[#13519C]/30'
                    : 'border-slate-200 bg-[#F8FAFC] text-slate-700 hover:bg-slate-100'
                }`}
              >
                <div className="font-bold text-xs">{preset.category}</div>
                <div className="text-[11px] text-slate-500 mt-1 line-clamp-2">{preset.title}</div>
              </button>
            ))}
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
            <div>
              <label className="block font-semibold text-slate-700 mb-1">Grade Scope</label>
              <select
                value={targetGrade}
                onChange={(e) => setTargetGrade(e.target.value)}
                className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-white text-slate-800 font-semibold"
              >
                <option value="all">All Grades (7–12) • ~330 Guardians</option>
                <option value="7">Grade 7 Households</option>
                <option value="8">Grade 8 Households</option>
                <option value="9">Grade 9 Households</option>
                <option value="10">Grade 10 Households</option>
                <option value="11">Grade 11 Households</option>
                <option value="12">Grade 12 Households</option>
              </select>
            </div>
            <div className="sm:col-span-2">
              <label className="block font-semibold text-slate-700 mb-1">Broadcast Headline</label>
              <input
                type="text"
                required
                value={title}
                onChange={(e) => setTitle(e.target.value)}
                className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-white text-slate-900 font-semibold"
              />
            </div>
          </div>

          <div>
            <label className="block font-semibold text-slate-700 mb-1">Structured Notice Summary</label>
            <textarea
              rows={3}
              required
              value={body}
              onChange={(e) => setBody(e.target.value)}
              className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-white text-slate-800 leading-relaxed"
            />
          </div>

          <div className="flex flex-wrap items-center justify-between gap-3 pt-2">
            <span className="text-slate-500 inline-flex items-center gap-1.5">
              <Users className="w-4 h-4 text-[#13519C]" />
              <span>
                Target audience: <strong>{estimatedGuardians} linked parent accounts</strong>
              </span>
            </span>

            <button
              type="submit"
              data-testid="btn-school-send-parent-broadcast"
              disabled={isSending}
              className="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-[#13519C] hover:bg-[#0f3e77] text-white font-bold shadow-xs transition cursor-pointer disabled:opacity-50"
            >
              <Send className="w-3.5 h-3.5" />
              <span>{isSending ? 'Broadcasting...' : 'Broadcast to Parent Inboxes'}</span>
            </button>
          </div>
        </form>
      </div>

      {/* Live Delivery & Parent Acknowledgement Ledger */}
      <div className="bg-white border border-slate-200/90 rounded-2xl p-6 shadow-xs space-y-3">
        <h3 className="text-base font-bold text-slate-900 font-afacad">
          Recent Parent Inbox Dispatches &amp; Read Receipts
        </h3>
        {history.length === 0 ? (
          <p className="text-xs text-slate-500">
            No custom broadcasts sent this session yet. Automated Sunday 18:00 Weekly Pulses run continuously.
          </p>
        ) : (
          <div className="space-y-2.5">
            {history.slice(0, 6).map((item) => (
              <div
                key={item.id}
                className="p-3.5 rounded-xl bg-[#F8FAFC] border border-slate-200 flex flex-col sm:flex-row sm:items-center justify-between gap-2 text-xs"
              >
                <div>
                  <div className="font-bold text-slate-900">{item.title}</div>
                  <div className="text-slate-500 mt-0.5 line-clamp-1">{item.body}</div>
                </div>
                <div className="flex items-center gap-2 shrink-0 font-mono">
                  <span className="px-2.5 py-1 rounded-lg bg-blue-50 text-[#13519C] border border-blue-200 font-bold">
                    {item.deliveredCount || 1} Delivered
                  </span>
                  <span className="px-2.5 py-1 rounded-lg bg-emerald-50 text-emerald-700 border border-emerald-200 font-bold inline-flex items-center gap-1">
                    <CheckCircle2 className="w-3.5 h-3.5" />
                    <span>{item.acknowledgedCount || 0} Acked</span>
                  </span>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </section>
  );
}

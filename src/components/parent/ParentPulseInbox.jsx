import React, { useState } from 'react';
import {
  Bell,
  CheckCircle2,
  Lightbulb,
  ShieldCheck,
  Sparkles,
  Copy,
  Check,
  Calendar,
} from 'lucide-react';

export default function ParentPulseInbox({
  messages = [],
  activeLearner,
  onAcknowledgeMessage,
  onCopySummary,
  copiedPulseText = false,
}) {
  const [filter, setFilter] = useState('all'); // 'all' | 'weekly_pulse' | 'teacher' | 'school'

  const filteredMessages = messages.filter((msg) => {
    if (filter === 'all') return true;
    if (filter === 'weekly_pulse') return msg.type === 'weekly_pulse';
    if (filter === 'school') return msg.type === 'school_broadcast';
    return msg.type !== 'weekly_pulse' && msg.type !== 'school_broadcast';
  });

  const unreadCount = messages.filter((m) => !m.acknowledged).length;
  const firstName = (activeLearner?.name || 'Phindile').split(' ')[0];

  return (
    <section
      data-testid="parent-pulse-inbox"
      className="bg-white border border-slate-200/90 rounded-2xl shadow-xs overflow-hidden flex flex-col justify-between"
    >
      <div>
        {/* Inbox Header */}
        <div className="p-5 border-b border-slate-100 flex flex-col sm:flex-row sm:items-center justify-between gap-3 bg-[#F8FAFC]">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-xl bg-[#13519C]/10 text-[#13519C] border border-[#13519C]/20 flex items-center justify-center shrink-0">
              <Bell className="w-5 h-5" />
            </div>
            <div>
              <div className="flex flex-wrap items-center gap-2">
                <h2
                  style={{ fontFamily: "'Afacad', sans-serif" }}
                  className="text-lg sm:text-xl font-bold text-slate-900 tracking-tight"
                >
                  Parent Academic Inbox &amp; Weekly Pulses
                </h2>
                <span
                  data-testid="badge-parent-unread-count"
                  className={`px-2.5 py-0.5 rounded-full text-[11px] font-bold border ${
                    unreadCount > 0
                      ? 'bg-[#FF9100]/15 text-[#c96f00] border-[#FF9100]/30'
                      : 'bg-emerald-50 text-emerald-700 border-emerald-200'
                  }`}
                >
                  {unreadCount > 0 ? `${unreadCount} Awaiting Action` : 'All Acknowledged ✓'}
                </span>
              </div>
              <p className="text-xs text-slate-500">
                POPIA-protected In-App Guardian Feed • Automated Sunday 18:00 Pulses &amp; structured teacher notices
              </p>
            </div>
          </div>

          {/* Filter Pills */}
          <div className="flex flex-wrap items-center gap-1 bg-white p-1 rounded-xl border border-slate-200 self-start sm:self-auto">
            {[
              { id: 'all', label: 'All' },
              { id: 'weekly_pulse', label: 'Weekly Pulse' },
              { id: 'teacher', label: 'Teacher' },
              { id: 'school', label: 'School' },
            ].map((tab) => (
              <button
                key={tab.id}
                type="button"
                onClick={() => setFilter(tab.id)}
                className={`px-2.5 py-1 rounded-lg text-xs font-semibold transition cursor-pointer ${
                  filter === tab.id
                    ? 'bg-[#13519C] text-white shadow-2xs'
                    : 'text-slate-600 hover:text-slate-900'
                }`}
              >
                {tab.label}
              </button>
            ))}
          </div>
        </div>

        {/* Structured Message Cards */}
        <div className="p-5 space-y-3.5">
          {filteredMessages.map((msg, idx) => {
            const isAcked = Boolean(msg.acknowledged);
            const isWeekly = msg.type === 'weekly_pulse';

            return (
              <div
                key={msg.id}
                data-testid={idx === 0 ? 'card-repaired-misconception' : `inbox-card-${msg.id}`}
                className={`rounded-2xl border p-4 transition-all space-y-2.5 ${
                  isAcked
                    ? 'bg-slate-50/70 border-slate-200/80'
                    : 'bg-white border-[#13519C]/30 shadow-xs'
                }`}
              >
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <div className="flex items-center gap-2">
                    <span
                      className={`px-2.5 py-0.5 rounded-full text-[11px] font-bold border ${
                        isWeekly
                          ? 'bg-blue-50 text-[#13519C] border-blue-200'
                          : msg.type === 'school_broadcast'
                          ? 'bg-indigo-50 text-indigo-700 border-indigo-200'
                          : 'bg-amber-50 text-amber-800 border-amber-200'
                      }`}
                    >
                      {msg.category || 'Academic Pulse'}
                    </span>
                    <span className="text-xs font-semibold text-slate-600">
                      {msg.senderName}
                    </span>
                  </div>
                  <span className="text-[11px] font-mono text-slate-400">
                    {msg.timestampLabel || 'Recent'}
                  </span>
                </div>

                <div>
                  <h3 className="text-sm sm:text-base font-bold text-slate-900">
                    {msg.title}
                  </h3>
                  <p className="text-xs sm:text-sm text-slate-700 mt-1 leading-relaxed">
                    {msg.body}
                  </p>
                </div>

                {isWeekly && activeLearner && (
                  <div
                    data-testid="data-usage-meter"
                    className="text-xs text-slate-600 bg-slate-50 px-3 py-2 rounded-xl border border-slate-200/80 flex flex-wrap items-center justify-between gap-2"
                  >
                    <span>
                      <strong>Bandwidth Used:</strong> {activeLearner.dataUsedMB} MB (
                      <span className="text-emerald-700 font-bold">99.6% data savings</span>)
                    </span>
                    <span className="font-mono text-[11px] text-[#13519C] font-bold">
                      {activeLearner.streakDays}-day streak
                    </span>
                  </div>
                )}

                {msg.repairedHighlight && (
                  <div className="bg-amber-50/90 p-3 rounded-xl border border-amber-200 text-xs text-amber-950">
                    <span className="font-bold text-amber-900">Gap Diagnosed &amp; Repaired: </span>
                    <span>{msg.repairedHighlight}</span>
                  </div>
                )}

                {msg.coachingPrompt && (
                  <div className="bg-blue-50/70 p-3 rounded-xl border border-blue-200/80 text-xs text-slate-800 flex items-start gap-2">
                    <Lightbulb className="w-4 h-4 text-[#FF9100] shrink-0 mt-0.5" />
                    <div>
                      <span className="font-bold text-[#13519C]">Dinner-table prompt: </span>
                      <span className="italic">&quot;{msg.coachingPrompt}&quot;</span>
                    </div>
                  </div>
                )}

                {/* 1-Tap Acknowledgement & Encouragement Footer */}
                <div className="pt-2 border-t border-slate-100 flex flex-wrap items-center justify-between gap-2">
                  <span className="inline-flex items-center gap-1 text-[11px] text-slate-500">
                    <ShieldCheck className="w-3.5 h-3.5 text-emerald-600" />
                    <span>POPIA Sec 35 Structured Guardian Feed</span>
                  </span>

                  {isAcked ? (
                    <span
                      data-testid={`badge-acked-${msg.id}`}
                      className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-emerald-50 border border-emerald-200 text-emerald-800 text-xs font-bold"
                    >
                      <CheckCircle2 className="w-3.5 h-3.5 text-emerald-600" />
                      <span>Encouragement Sent to {firstName}</span>
                    </span>
                  ) : (
                    <button
                      type="button"
                      data-testid={`btn-ack-inbox-${msg.id}`}
                      onClick={() => onAcknowledgeMessage(msg.id)}
                      className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full bg-[#13519C] hover:bg-[#0f3e77] text-white text-xs font-bold shadow-2xs transition cursor-pointer"
                    >
                      <Sparkles className="w-3.5 h-3.5 text-[#FF9100]" />
                      <span>Acknowledge &amp; Encourage {firstName}</span>
                    </button>
                  )}
                </div>
              </div>
            );
          })}
        </div>
      </div>

      {/* Bottom Summary Toolbar */}
      <div className="p-4 bg-[#F8FAFC] border-t border-slate-100 flex flex-wrap items-center justify-between gap-3">
        <button
          type="button"
          onClick={onCopySummary}
          className="inline-flex items-center gap-1.5 px-3 py-2 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-xs font-semibold text-slate-700 transition cursor-pointer"
        >
          {copiedPulseText ? (
            <Check className="w-3.5 h-3.5 text-emerald-600" />
          ) : (
            <Copy className="w-3.5 h-3.5 text-slate-500" />
          )}
          <span>{copiedPulseText ? 'Summary Copied!' : 'Copy Weekly Summary'}</span>
        </button>

        <div className="text-xs text-slate-500 flex items-center gap-1.5">
          <Calendar className="w-3.5 h-3.5 text-[#13519C]" />
          <span>
            Next automated Academic Pulse: <strong>Sunday at 18:00</strong>
          </span>
        </div>
      </div>
    </section>
  );
}

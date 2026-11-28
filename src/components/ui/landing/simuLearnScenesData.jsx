import React from 'react';
import {
  CheckCircle2,
  AlertTriangle,
  Play,
  BookOpen,
  Lightbulb,
  RotateCcw,
  ArrowRight,
  Sparkles,
} from 'lucide-react';

function QuestionCardShell({ marks, children }) {
  return (
    <div
      data-testid="simu-question-card"
      className="rounded-2xl border border-[#EAE5DC] bg-[#FAF8F3] p-3.5 sm:p-4 shadow-2xs space-y-2.5"
    >
      <div className="pb-2 border-b border-[#EAE5DC] flex items-center justify-between gap-2">
        <div className="flex items-center gap-1.5">
          <span className="w-5 h-5 rounded-full bg-[#13519C] text-white inline-flex items-center justify-center text-[11px] font-extrabold">
            ?
          </span>
          <span style={{ fontFamily: 'Afacad, sans-serif' }} className="font-bold text-sm text-[#13519C]">
            Question
          </span>
        </div>
        <span className="px-2.5 py-0.5 rounded-full bg-white border border-[#E2DDD2] text-[#0B2E5A] font-mono text-[10px] font-bold">
          {marks} Marks
        </span>
      </div>
      {children}
    </div>
  );
}

function AnswerCardShell({ statusHint = null, children, appendedResponse = null }) {
  return (
    <div
      data-testid="simu-answer-card"
      className="rounded-2xl border border-slate-200/90 bg-white p-3.5 sm:p-4 shadow-2xs space-y-3"
    >
      <div className="flex items-center justify-between border-b border-slate-100 pb-1.5">
        <span className="text-[10px] font-bold uppercase tracking-wider text-slate-500 font-mono">
          Working &amp; Answer
        </span>
        {statusHint && (
          <span className="text-[10px] font-semibold text-[#13519C]">{statusHint}</span>
        )}
      </div>
      {children}
      {appendedResponse && (
        <div data-testid="simu-appended-response" className="pt-1 space-y-2.5">
          {appendedResponse}
        </div>
      )}
    </div>
  );
}

function SubmitActionRow({ isClicking = false, label = 'Submit Answer' }) {
  return (
    <div className="flex items-center justify-end pt-0.5">
      <span
        className={`relative inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-[#13519C] text-white text-xs font-bold ${
          isClicking ? 'btn-simulated-click' : 'shadow-2xs'
        }`}
      >
        <span>{label}</span>
        {isClicking && (
          <span className="simu-pointer text-sm leading-none" aria-hidden="true">
            👆
          </span>
        )}
      </span>
    </div>
  );
}

function AppendedVerdictBanner({
  state = 'full', // 'full' | 'partial'
  earned,
  max,
  title,
  subcopy,
  yourAnswer,
  expectedAnswer,
  compact = false,
}) {
  const isFull = state === 'full';
  const cardCls = isFull
    ? 'border-emerald-300 bg-emerald-50/90 text-emerald-950'
    : 'border-amber-300 bg-amber-50/90 text-amber-950';
  const iconCls = isFull ? 'bg-emerald-600 text-white' : 'bg-amber-500 text-white';
  const badgeCls = isFull
    ? 'bg-white border-emerald-200 text-emerald-700'
    : 'bg-white border-amber-200 text-amber-800';

  return (
    <div className={`rounded-2xl border p-3.5 space-y-2.5 ${cardCls}`}>
      <div className="flex flex-wrap items-center justify-between gap-2.5">
        <div className="flex items-center gap-2.5 min-w-0 flex-1">
          <span className={`w-7 h-7 rounded-full flex items-center justify-center shrink-0 ${iconCls}`}>
            {isFull ? <CheckCircle2 className="w-4 h-4" /> : <AlertTriangle className="w-4 h-4" />}
          </span>
          <div className="min-w-0">
            <div style={{ fontFamily: 'Afacad, sans-serif' }} className="text-sm sm:text-base font-bold leading-tight">
              {title}
            </div>
            <div className="text-[11px] opacity-90 leading-snug">{subcopy}</div>
          </div>
        </div>
        <div className={`px-3 py-1 rounded-xl border text-center shrink-0 ${badgeCls}`}>
          <span className="block text-[9px] font-bold uppercase tracking-wider opacity-75">Awarded</span>
          <span className="font-mono text-sm font-extrabold">
            {earned} / {max}
          </span>
        </div>
      </div>

      {!compact && yourAnswer && expectedAnswer && (
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 pt-2 border-t border-black/10 text-xs">
          <div className="bg-white/95 rounded-xl border border-slate-200 p-2">
            <span className="text-[9px] font-bold uppercase tracking-wider text-slate-500 block">Your Working</span>
            <span className="font-mono font-semibold text-slate-900 text-[11px]">{yourAnswer}</span>
          </div>
          <div className="bg-white/95 rounded-xl border border-slate-200 p-2">
            <span className="text-[9px] font-bold uppercase tracking-wider text-[#13519C] block">
              Verified Target
            </span>
            <span className="font-mono font-semibold text-slate-900 text-[11px]">{expectedAnswer}</span>
          </div>
        </div>
      )}
    </div>
  );
}

function LedgerTable({ rows, borderCls = 'border-slate-200', showMarks = false, title = 'Account' }) {
  return (
    <div className={`overflow-hidden rounded-xl border ${borderCls} text-xs bg-white`}>
      <table className="w-full text-left border-collapse">
        <thead>
          <tr className="bg-slate-50 border-b border-slate-200 text-slate-500 font-semibold text-[11px]">
            <th className="py-1.5 px-3">{title}</th>
            <th className="py-1.5 px-3 text-right">Debit (R)</th>
            <th className="py-1.5 px-3 text-right">Credit (R)</th>
            {showMarks && <th className="py-1.5 px-3 text-right">Mark</th>}
          </tr>
        </thead>
        <tbody className="divide-y divide-slate-100 font-mono text-[11px]">
          {rows.map((r) => (
            <tr key={r.acc} className={r.rowCls || ''}>
              <td className={`py-1.5 px-3 font-sans font-semibold text-[#0B2E5A] ${r.indent ? 'pl-5' : ''}`}>
                {r.acc}
              </td>
              <td className={`py-1.5 px-3 text-right ${r.drCls || 'text-slate-400'}`}>{r.dr}</td>
              <td className={`py-1.5 px-3 text-right ${r.crCls || 'text-slate-400'}`}>
                {r.cr}
                {r.caret && <span className="typing-caret" />}
              </td>
              {showMarks && (
                <td className="py-1.5 px-3 text-right text-emerald-700 font-sans font-bold">{r.mk}</td>
              )}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

function GalvanicPlateWithPin({ verified = false, large = false }) {
  const pinStroke = verified ? '#10B981' : '#FF9100';
  return (
    <div className={`${large ? '' : 'sm:col-span-5'} relative rounded-xl border border-slate-200 bg-white overflow-hidden`}>
      <img
        src="/diagrams/galvanic_cell_textbook.jpg"
        alt="Galvanic cell apparatus diagram"
        className={`w-full ${large ? 'h-[155px]' : 'h-[124px]'} object-contain bg-white`}
      />
      <svg viewBox="0 0 600 450" className="absolute inset-0 w-full h-full pointer-events-none">
        <polyline points="262,158 135,158 72,158" fill="none" stroke={pinStroke} strokeWidth="4" />
        <rect x="256" y="152" width="12" height="12" rx="6" fill={pinStroke} />
        <rect x="32" y="136" width="44" height="44" rx="22" fill={pinStroke} />
        <text
          x="54"
          y="166"
          textAnchor="middle"
          fill="#FFFFFF"
          fontFamily="Inter,sans-serif"
          fontWeight="800"
          fontSize="22"
        >
          B
        </text>
      </svg>
    </div>
  );
}

export const SIMULEARN_SCENES = {
  // =========================================================================
  // MATHEMATICS — Partial Credit -> Spatial Pull-Back into SimuLearn & Memo
  // =========================================================================
  maths: {
    id: 'maths',
    tabLabel: 'Mathematics',
    floatingPill: 'Mathematics · SimuLearn Step Repair',
    eyebrow: 'Mathematics · Grade 10',
    heading: 'Quadratic Equations',
    mobileChip: 'Mathematics · Gr 10',
    marks: 4,
    beats: [
      {
        badge: 'Prompt Ready',
        mastery: 72,
        examReady: false,
        haloActive: false,
        desktop: (
          <>
            <QuestionCardShell marks={4}>
              <p className="text-xs sm:text-sm text-[#1E2022] font-medium">
                Solve for <span className="font-mono font-bold text-[#0B2E5A]">x</span>:{' '}
                <span className="font-mono font-bold text-[#0B2E5A]">2x² − 5x − 3 = 0</span>
              </p>
            </QuestionCardShell>
            <AnswerCardShell>
              <div className="rounded-xl border-2 border-[#13519C]/30 bg-slate-50/50 px-3.5 py-2.5 text-xs text-slate-400 font-mono">
                <span className="typing-caret" />
                Enter factorisation &amp; roots...
              </div>
              <SubmitActionRow isClicking={false} />
            </AnswerCardShell>
          </>
        ),
        mobile: (
          <div className="space-y-2.5">
            <div data-testid="simu-question-card" className="rounded-xl bg-[#FAF8F3] p-2.5 border border-[#EAE5DC] text-[11px]">
              <div className="flex justify-between items-center mb-1">
                <span className="font-bold text-[#13519C]">? Question</span>
                <span className="font-mono text-[10px] px-1.5 py-0.5 rounded bg-white border border-[#E2DDD2] text-[#0B2E5A]">4 Marks</span>
              </div>
              <div className="font-semibold text-[#0B2E5A]">
                Solve for x: <span className="font-mono">2x² − 5x − 3 = 0</span>
              </div>
            </div>
            <div data-testid="simu-answer-card" className="rounded-xl bg-white p-2.5 border-2 border-[#13519C]/30 text-[11px] font-mono text-slate-400">
              <span className="typing-caret" />
              Type your working...
            </div>
            <div className="rounded-xl bg-[#13519C] text-white text-center py-2 text-[11px] font-bold">Submit Answer</div>
          </div>
        ),
      },
      {
        badge: 'Submitting Working',
        mastery: 72,
        examReady: false,
        haloActive: false,
        desktop: (
          <>
            <QuestionCardShell marks={4}>
              <p className="text-xs sm:text-sm text-[#1E2022] font-medium">
                Solve for <span className="font-mono font-bold text-[#0B2E5A]">x</span>:{' '}
                <span className="font-mono font-bold text-[#0B2E5A]">2x² − 5x − 3 = 0</span>
              </p>
            </QuestionCardShell>
            <AnswerCardShell statusHint="Phindile entering algebraic steps...">
              <div className="rounded-xl border-2 border-[#13519C] bg-[#F4F8FD] px-3.5 py-2.5 font-mono text-xs sm:text-sm text-[#0B2E5A] space-y-0.5">
                <div>(2x − 1)(x + 3) = 0</div>
                <div>
                  x = 1/2 or x = −3<span className="typing-caret" />
                </div>
              </div>
              <SubmitActionRow isClicking={true} />
            </AnswerCardShell>
          </>
        ),
        mobile: (
          <div className="space-y-2">
            <div data-testid="simu-question-card" className="rounded-xl bg-[#FAF8F3] p-2.5 border border-[#EAE5DC] text-[11px] font-semibold text-[#0B2E5A]">
              Solve for x: <span className="font-mono">2x² − 5x − 3 = 0</span>
            </div>
            <div data-testid="simu-answer-card" className="rounded-xl bg-[#F4F8FD] p-2.5 border-2 border-[#13519C] font-mono text-[11px] text-[#0B2E5A] space-y-0.5">
              <div>(2x − 1)(x + 3) = 0</div>
              <div>
                x = 1/2 or x = −3<span className="typing-caret" />
              </div>
            </div>
            <div className="rounded-xl bg-[#13519C] text-white text-center py-2 text-[11px] font-bold btn-simulated-click">
              Submit Answer 👆
            </div>
          </div>
        ),
      },
      {
        badge: 'Part-Mark Verdict · 2/4',
        mastery: 74,
        examReady: false,
        haloActive: true,
        desktop: (
          <>
            <QuestionCardShell marks={4}>
              <p className="text-xs sm:text-sm text-[#1E2022] font-medium">
                Solve for <span className="font-mono font-bold text-[#0B2E5A]">x</span>:{' '}
                <span className="font-mono font-bold text-[#0B2E5A]">2x² − 5x − 3 = 0</span>
              </p>
            </QuestionCardShell>
            <AnswerCardShell
              statusHint="Marked with consequential accuracy [CA]"
              appendedResponse={
                <AppendedVerdictBanner
                  state="partial"
                  earned={2}
                  max={4}
                  title="Partial Credit Awarded — Sign Slip Detected"
                  subcopy="You earned consequential root credit [2CA], while SimuLearn pinpoints the middle-term factor sign."
                  yourAnswer="(2x − 1)(x + 3) = 0 ⇒ x = 1/2 or −3"
                  expectedAnswer="(2x + 1)(x − 3) = 0 ⇒ x = −1/2 or 3"
                />
              }
            >
              <div className="rounded-xl border border-amber-300 bg-amber-50/35 px-3.5 py-2 font-mono text-xs text-[#0B2E5A] flex flex-wrap items-center justify-between gap-2">
                <span>(2x − 1)(x + 3) = 0  ⇒  x = 1/2 or x = −3</span>
                <span className="text-[10px] font-sans font-bold text-amber-800 bg-white px-2 py-0.5 rounded border border-amber-200">
                  ✗ 0M factor sign · ✓ 2CA roots
                </span>
              </div>
            </AnswerCardShell>
          </>
        ),
        mobile: (
          <div className="space-y-2">
            <div data-testid="simu-question-card" className="rounded-xl bg-[#FAF8F3] p-2 border border-[#EAE5DC] text-[10px] font-semibold text-[#0B2E5A]">
              ? Question: Solve <span className="font-mono">2x² − 5x − 3 = 0</span>
            </div>
            <div data-testid="simu-answer-card" className="rounded-xl bg-white p-2.5 border border-slate-200 space-y-2 text-[10px]">
              <div className="font-mono text-slate-800 bg-amber-50/50 p-1.5 rounded border border-amber-200">
                (2x − 1)(x + 3) = 0 ⇒ x = 1/2 ; −3
              </div>
              <div data-testid="simu-appended-response" className="rounded-xl bg-amber-50 p-2.5 border border-amber-300 space-y-1.5">
                <div className="flex justify-between font-bold text-amber-950">
                  <span>Partial Credit [2CA]</span>
                  <span className="font-mono">2 / 4</span>
                </div>
                <div className="flex gap-1.5 pt-1">
                  <span className="px-2 py-1 rounded-lg bg-[#13519C] text-white font-bold">▶ Watch SimuLearn</span>
                  <span className="px-2 py-1 rounded-lg bg-white border border-slate-200 text-[#0B2E5A] font-bold">Official Memo</span>
                </div>
              </div>
            </div>
          </div>
        ),
      },
      {
        badge: 'SimuLearn Companion Active',
        mastery: 74,
        examReady: false,
        haloActive: true,
        desktop: (
          <>
            <QuestionCardShell marks={4}>
              <p className="text-xs sm:text-sm text-[#1E2022] font-medium">
                Solve for <span className="font-mono font-bold text-[#0B2E5A]">x</span>:{' '}
                <span className="font-mono font-bold text-[#0B2E5A]">2x² − 5x − 3 = 0</span>
              </p>
            </QuestionCardShell>
            <AnswerCardShell
              statusHint="Synced with SimuLearn Companion →"
              appendedResponse={
                <AppendedVerdictBanner
                  state="partial"
                  earned={2}
                  max={4}
                  compact={true}
                  title="2 / 4 Consequential Marks Banked"
                  subcopy="SimuLearn highlights the middle-term cross-product repair beside your workspace."
                />
              }
            >
              <div className="rounded-xl border border-amber-300 bg-amber-50/35 px-3.5 py-2 font-mono text-xs text-[#0B2E5A] flex items-center justify-between gap-2">
                <span>(2x − 1)(x + 3) = 0  ⇒  x = 1/2 or −3</span>
                <span className="text-[10px] font-sans font-bold text-amber-800">2CA</span>
              </div>
            </AnswerCardShell>
          </>
        ),
        companion: (
          <div className="h-full flex flex-col justify-between gap-3">
            <div>
              <div className="flex items-center justify-between pb-2.5 border-b border-slate-100">
                <span className="inline-flex items-center gap-1.5 text-xs font-bold text-[#13519C]">
                  <Play className="w-3.5 h-3.5 fill-[#FF9100] text-[#FF9100]" />
                  SimuLearn Visual Replay
                </span>
                <span className="text-[10px] font-mono font-bold px-2 py-0.5 rounded-full bg-[#F4F8FD] text-[#13519C]">
                  Official Memo · 4 Marks
                </span>
              </div>

              <div className="mt-3 space-y-2 font-mono text-xs">
                <div className="p-2.5 rounded-xl bg-slate-50 border border-slate-200/80 text-slate-600">
                  2x² − 5x − 3 = 0
                </div>
                <div className="p-2.5 rounded-xl bg-[#F4F8FD] border border-[#13519C]/35 text-[#0B2E5A] flex items-center justify-between gap-2">
                  <span className="font-bold">(2x + 1)(x − 3) = 0</span>
                  <span className="font-sans text-[10px] font-bold text-emerald-700 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">
                    ✓ 2M factors
                  </span>
                </div>
                <div className="p-2.5 rounded-xl bg-emerald-50/70 border border-emerald-200 text-emerald-950 flex items-center justify-between gap-2">
                  <span className="font-bold">x = −1/2 or x = 3</span>
                  <span className="font-sans text-[10px] font-bold text-emerald-700 bg-white px-2 py-0.5 rounded border border-emerald-200">
                    ✓ 2A roots
                  </span>
                </div>
              </div>
            </div>

            <div className="space-y-2.5">
              <div className="rounded-xl border border-amber-200 bg-amber-50/90 p-3 text-[11px] text-amber-950">
                <div className="font-bold flex items-center gap-1 uppercase text-[10px] text-amber-900">
                  <Lightbulb className="w-3 h-3 text-[#FF9100]" /> Outer + Inner Check
                </div>
                <p className="mt-1 leading-snug">
                  (2x)(−3) + (+1)(x) = <strong>−6x + x = −5x</strong>, matching the middle term.
                </p>
              </div>
              <div className="grid grid-cols-2 gap-2 text-[11px] font-bold">
                <span className="py-2 px-2.5 rounded-xl bg-[#13519C] text-white text-center inline-flex items-center justify-center gap-1.5">
                  <RotateCcw className="w-3 h-3" /> Try Isomorphic Twin
                </span>
                <span className="py-2 px-2.5 rounded-xl bg-[#FFF6EB] text-[#0B2E5A] border border-[#FF9100]/35 text-center inline-flex items-center justify-center gap-1">
                  <BookOpen className="w-3 h-3 text-[#FF9100]" /> Full Steps
                </span>
              </div>
            </div>
          </div>
        ),
        mobile: (
          <div className="space-y-2">
            <div data-testid="simu-question-card" className="rounded-xl bg-[#FAF8F3] p-2 border border-[#EAE5DC] text-[10px] font-semibold text-[#0B2E5A]">
              ? Question: Solve <span className="font-mono">2x² − 5x − 3 = 0</span>
            </div>
            <div data-testid="simu-answer-card" className="rounded-xl bg-white p-2.5 border border-slate-200 space-y-2 text-[10px]">
              <div className="font-mono text-slate-700">Your Working: (2x − 1)(x + 3) = 0</div>
              <div data-testid="simu-appended-response" className="rounded-xl border border-blue-200 bg-[#F4F8FD] p-2.5 space-y-1.5">
                <div className="font-bold text-[#13519C]">SimuLearn Step Repair</div>
                <div className="font-mono text-slate-800">
                  ✓ (2x + 1)(x − 3) = 0 [2M]
                  <br />✓ x = −1/2 or x = 3 [2A]
                </div>
                <div className="flex gap-1.5 pt-1 font-bold">
                  <span className="px-2 py-1 rounded bg-[#13519C] text-white">↻ Try Similar</span>
                </div>
              </div>
            </div>
          </div>
        ),
      },
    ],
  },

  // =========================================================================
  // ACCOUNTING — 2D Double-Entry Ledger -> Spatial Pull-Back Audit & Unlock
  // =========================================================================
  accounting: {
    id: 'accounting',
    tabLabel: 'Accounting',
    floatingPill: 'Accounting · 2D Double-Entry Ledger',
    eyebrow: 'Accounting · Grade 10',
    heading: 'General Journal & Inclusive VAT',
    mobileChip: 'Accounting · Gr 10',
    marks: 5,
    beats: [
      {
        badge: '2D Ledger Ready',
        mastery: 78,
        examReady: false,
        haloActive: false,
        desktop: (
          <>
            <QuestionCardShell marks={5}>
              <p className="text-xs sm:text-sm text-[#1E2022] font-medium">
                Record cash sales receipt of <span className="font-mono font-bold text-[#0B2E5A]">R2 300,00</span>{' '}
                (inclusive of 15% VAT) in the double-entry ledger below.
              </p>
            </QuestionCardShell>
            <AnswerCardShell>
              <LedgerTable
                rows={[
                  { acc: 'Bank', dr: '0,00', cr: '—' },
                  { acc: 'Sales', indent: true, dr: '—', cr: '0,00', caret: true },
                  { acc: 'Output VAT', indent: true, dr: '—', cr: '0,00' },
                ]}
              />
              <SubmitActionRow isClicking={false} />
            </AnswerCardShell>
          </>
        ),
        mobile: (
          <div className="space-y-2">
            <div data-testid="simu-question-card" className="rounded-xl bg-[#FAF8F3] p-2.5 border border-[#EAE5DC] text-[11px] font-semibold text-[#0B2E5A]">
              ? Cash sales R2 300,00 (incl. 15% VAT) · 5 Marks
            </div>
            <div data-testid="simu-answer-card" className="rounded-xl bg-white p-2.5 border border-slate-200 font-mono text-[10px] text-slate-400 space-y-1">
              <div className="flex justify-between"><span>Dr Bank</span><span>0,00</span></div>
              <div className="flex justify-between"><span>Cr Sales</span><span><span className="typing-caret" />0,00</span></div>
              <div className="flex justify-between"><span>Cr Output VAT</span><span>0,00</span></div>
            </div>
            <div className="rounded-xl bg-[#13519C] text-white text-center py-2 text-[11px] font-bold">Submit Answer</div>
          </div>
        ),
      },
      {
        badge: 'Entering VAT Split',
        mastery: 78,
        examReady: false,
        haloActive: false,
        desktop: (
          <>
            <QuestionCardShell marks={5}>
              <p className="text-xs sm:text-sm text-[#1E2022] font-medium">
                Record cash sales receipt of <span className="font-mono font-bold text-[#0B2E5A]">R2 300,00</span>{' '}
                (inclusive of 15% VAT) in the double-entry ledger below.
              </p>
            </QuestionCardShell>
            <AnswerCardShell statusHint="Applying 100/115 & 15/115 split...">
              <LedgerTable
                borderCls="border-[#13519C]/50"
                rows={[
                  { acc: 'Bank', dr: '2 300,00', cr: '—', drCls: 'font-semibold text-slate-800' },
                  { acc: 'Sales', indent: true, rowCls: 'bg-[#F4F8FD]', dr: '—', cr: '2 000,00', crCls: 'font-bold text-[#0B2E5A]' },
                  { acc: 'Output VAT', indent: true, rowCls: 'bg-[#F4F8FD]', dr: '—', cr: '30', crCls: 'font-bold text-[#13519C]', caret: true },
                ]}
              />
              <SubmitActionRow isClicking={false} />
            </AnswerCardShell>
          </>
        ),
        mobile: (
          <div className="space-y-2">
            <div data-testid="simu-question-card" className="rounded-xl bg-[#FAF8F3] p-2.5 border border-[#EAE5DC] text-[10px] font-semibold text-[#0B2E5A]">
              ? Cash sales R2 300,00 (incl. 15% VAT)
            </div>
            <div data-testid="simu-answer-card" className="rounded-xl bg-white p-2.5 border border-[#13519C]/50 font-mono text-[10px] space-y-1">
              <div className="flex justify-between"><span>Dr Bank</span><span>2 300,00</span></div>
              <div className="flex justify-between text-[#13519C] font-bold"><span>Cr Sales</span><span>2 000,00</span></div>
              <div className="flex justify-between text-[#13519C] font-bold"><span>Cr Output VAT</span><span>30<span className="typing-caret" /></span></div>
            </div>
          </div>
        ),
      },
      {
        badge: 'Submitting Balanced Ledger',
        mastery: 78,
        examReady: false,
        haloActive: false,
        desktop: (
          <>
            <QuestionCardShell marks={5}>
              <p className="text-xs sm:text-sm text-[#1E2022] font-medium">
                Record cash sales receipt of <span className="font-mono font-bold text-[#0B2E5A]">R2 300,00</span>{' '}
                (inclusive of 15% VAT) in the double-entry ledger below.
              </p>
            </QuestionCardShell>
            <AnswerCardShell statusHint="Dr = Cr = R2 300,00 · Submitting">
              <LedgerTable
                borderCls="border-2 border-[#13519C]"
                rows={[
                  { acc: 'Bank', dr: '2 300,00', cr: '—', drCls: 'font-semibold text-slate-800' },
                  { acc: 'Sales', indent: true, rowCls: 'bg-[#F4F8FD]', dr: '—', cr: '2 000,00', crCls: 'font-bold text-[#0B2E5A]' },
                  { acc: 'Output VAT', indent: true, rowCls: 'bg-[#F4F8FD]', dr: '—', cr: '300,00', crCls: 'font-bold text-[#0B2E5A]', caret: true },
                ]}
              />
              <SubmitActionRow isClicking={true} />
            </AnswerCardShell>
          </>
        ),
        mobile: (
          <div className="space-y-2">
            <div data-testid="simu-question-card" className="rounded-xl bg-[#FAF8F3] p-2 border border-[#EAE5DC] text-[10px] font-semibold text-[#0B2E5A]">
              ? Cash sales R2 300,00 (incl. 15% VAT)
            </div>
            <div data-testid="simu-answer-card" className="rounded-xl bg-white p-2.5 border-2 border-[#13519C] font-mono text-[10px] space-y-1">
              <div className="flex justify-between"><span>Dr Bank</span><span>2 300,00</span></div>
              <div className="flex justify-between text-[#0B2E5A] font-bold"><span>Cr Sales</span><span>2 000,00</span></div>
              <div className="flex justify-between text-[#0B2E5A] font-bold"><span>Cr Output VAT</span><span>300,00</span></div>
            </div>
            <div className="rounded-xl bg-[#13519C] text-white text-center py-2 text-[11px] font-bold btn-simulated-click">
              Submit Answer 👆
            </div>
          </div>
        ),
      },
      {
        badge: 'Full Marks · Exam Unlocked',
        mastery: 86,
        examReady: true,
        haloActive: true,
        desktop: (
          <>
            <QuestionCardShell marks={5}>
              <p className="text-xs sm:text-sm text-[#1E2022] font-medium">
                Record cash sales receipt of <span className="font-mono font-bold text-[#0B2E5A]">R2 300,00</span>{' '}
                (inclusive of 15% VAT) in the double-entry ledger below.
              </p>
            </QuestionCardShell>
            <AnswerCardShell
              statusHint="All 3 ledger cells verified"
              appendedResponse={
                <AppendedVerdictBanner
                  state="full"
                  earned={5}
                  max={5}
                  compact={true}
                  title="Full Marks Verified — Balanced Double Entry"
                  subcopy="Cell-level grading confirmed Bank, exclusive Sales, and 15/115 Output VAT."
                />
              }
            >
              <LedgerTable
                borderCls="border-emerald-300"
                showMarks={true}
                rows={[
                  { acc: 'Bank', dr: '2 300,00', cr: '—', drCls: 'font-semibold text-slate-800', mk: '✓ 1A' },
                  { acc: 'Sales', indent: true, rowCls: 'bg-emerald-50/40', dr: '—', cr: '2 000,00', crCls: 'font-bold text-emerald-800', mk: '✓ 2M' },
                  { acc: 'Output VAT', indent: true, rowCls: 'bg-emerald-50/40', dr: '—', cr: '300,00', crCls: 'font-bold text-emerald-800', mk: '✓ 2M' },
                ]}
              />
            </AnswerCardShell>
          </>
        ),
        companion: (
          <div className="h-full flex flex-col justify-between gap-3">
            <div>
              <div className="flex items-center justify-between pb-2.5 border-b border-slate-100">
                <span className="inline-flex items-center gap-1.5 text-xs font-bold text-emerald-700">
                  <Sparkles className="w-3.5 h-3.5 text-[#FF9100]" />
                  Cell-by-Cell Ledger Audit
                </span>
                <span className="text-[10px] font-mono font-bold px-2 py-0.5 rounded-full bg-emerald-50 text-emerald-700 border border-emerald-200">
                  5 / 5 Marks
                </span>
              </div>

              <div className="mt-3 space-y-2 text-xs">
                <div className="p-2.5 rounded-xl bg-slate-50 border border-slate-200/80 flex items-center justify-between font-mono text-[11px]">
                  <span className="text-slate-700">Sales: 2 300 × 100/115</span>
                  <strong className="text-[#0B2E5A]">R2 000,00 [2M]</strong>
                </div>
                <div className="p-2.5 rounded-xl bg-slate-50 border border-slate-200/80 flex items-center justify-between font-mono text-[11px]">
                  <span className="text-slate-700">VAT: 2 300 × 15/115</span>
                  <strong className="text-[#0B2E5A]">R300,00 [2M]</strong>
                </div>
                <div className="p-2.5 rounded-xl bg-emerald-50/80 border border-emerald-200 flex items-center justify-between font-mono text-[11px]">
                  <span className="text-emerald-900">Must-Be-Empty Cells</span>
                  <strong className="text-emerald-700">0 Deductions ✓</strong>
                </div>
              </div>
            </div>

            <div className="rounded-2xl border border-[#FF9100]/35 bg-[#FFF6EB] p-3.5 space-y-2">
              <div className="flex items-center justify-between">
                <span className="text-[11px] font-bold uppercase tracking-wider text-[#B45309]">
                  Mastery Milestone Reached
                </span>
                <span className="font-mono text-xs font-extrabold text-[#13519C]">78% → 86%</span>
              </div>
              <p className="text-[11px] text-slate-700 leading-snug">
                Crossing 80% unlocks <strong>Timed Exam Mode</strong> while letting you keep practicing at your own pace.
              </p>
              <div className="pt-0.5 flex items-center justify-end">
                <span className="inline-flex items-center gap-1 px-3 py-1.5 rounded-xl bg-[#FF9100] text-white text-[11px] font-bold">
                  <span>Next Question</span>
                  <ArrowRight className="w-3 h-3" />
                </span>
              </div>
            </div>
          </div>
        ),
        mobile: (
          <div className="space-y-2">
            <div data-testid="simu-question-card" className="rounded-xl bg-[#FAF8F3] p-2 border border-[#EAE5DC] text-[10px] font-semibold text-[#0B2E5A]">
              ? Cash sales R2 300,00 (incl. 15% VAT)
            </div>
            <div data-testid="simu-answer-card" className="rounded-xl bg-white p-2.5 border border-slate-200 space-y-2 text-[10px]">
              <div className="font-mono space-y-0.5 text-emerald-900">
                <div>Dr Bank: 2 300,00 ✓ 1A</div>
                <div>Cr Sales: 2 000,00 ✓ 2M · Cr VAT: 300,00 ✓ 2M</div>
              </div>
              <div data-testid="simu-appended-response" className="rounded-xl bg-emerald-50 p-2.5 border border-emerald-300 flex justify-between items-center">
                <span className="font-bold text-emerald-950">✓ Full Marks · Exam Unlocked</span>
                <span className="font-mono font-extrabold text-emerald-700">5 / 5</span>
              </div>
            </div>
          </div>
        ),
      },
    ],
  },

  // =========================================================================
  // PHYSICAL SCIENCES — Guided Hint Retry -> Spatial Companion Verification
  // =========================================================================
  sciences: {
    id: 'sciences',
    tabLabel: 'Physical Sciences',
    floatingPill: 'Physical Sciences · Guided Diagram Retry',
    eyebrow: 'Physical Sciences · Grade 12',
    heading: 'Galvanic Electrochemical Cell',
    mobileChip: 'Physical Sciences · Gr 12',
    marks: 4,
    beats: [
      {
        badge: 'Diagram Plate Ready',
        mastery: 76,
        examReady: false,
        haloActive: false,
        desktop: (
          <>
            <QuestionCardShell marks={4}>
              <div className="grid grid-cols-1 sm:grid-cols-12 gap-3 items-center">
                <GalvanicPlateWithPin verified={false} />
                <p className="sm:col-span-7 text-xs sm:text-sm font-medium text-[#1E2022] leading-relaxed">
                  Study the galvanic cell apparatus. Identify component <strong>B</strong> and write the oxidation half-reaction at the zinc anode.
                </p>
              </div>
            </QuestionCardShell>
            <AnswerCardShell>
              <div className="rounded-xl border-2 border-[#13519C]/30 bg-slate-50 px-3.5 py-2 font-mono text-xs text-slate-400">
                <span className="typing-caret" />
                Enter Pin B label &amp; anode half-reaction...
              </div>
              <SubmitActionRow isClicking={false} />
            </AnswerCardShell>
          </>
        ),
        mobile: (
          <div className="space-y-2">
            <div data-testid="simu-question-card" className="rounded-xl bg-[#FAF8F3] p-2 border border-[#EAE5DC] space-y-1 text-[10px]">
              <img src="/diagrams/galvanic_cell_textbook.jpg" alt="Galvanic cell mobile view" className="w-full h-20 object-contain bg-white rounded-lg" />
              <div className="font-semibold text-[#0B2E5A]">Identify component B &amp; anode half-reaction · 4 Marks</div>
            </div>
            <div data-testid="simu-answer-card" className="rounded-xl bg-white p-2.5 border border-[#13519C]/30 text-[10px] font-mono text-slate-400">
              <span className="typing-caret" />Enter Pin B...
            </div>
          </div>
        ),
      },
      {
        badge: 'First Attempt Submitted',
        mastery: 76,
        examReady: false,
        haloActive: false,
        desktop: (
          <>
            <QuestionCardShell marks={4}>
              <div className="grid grid-cols-1 sm:grid-cols-12 gap-3 items-center">
                <GalvanicPlateWithPin verified={false} />
                <p className="sm:col-span-7 text-xs sm:text-sm font-medium text-[#1E2022] leading-relaxed">
                  Study the galvanic cell apparatus. Identify component <strong>B</strong> and write the oxidation half-reaction at the zinc anode.
                </p>
              </div>
            </QuestionCardShell>
            <AnswerCardShell statusHint="Submitting initial attempt...">
              <div className="rounded-xl border-2 border-[#13519C] bg-[#F4F8FD] px-3.5 py-2 font-mono text-xs text-[#0B2E5A] space-y-0.5">
                <div>Pin B: <strong>Zinc Anode</strong></div>
                <div>
                  Zn → Zn²⁺ + 2e⁻<span className="typing-caret" />
                </div>
              </div>
              <SubmitActionRow isClicking={true} />
            </AnswerCardShell>
          </>
        ),
        mobile: (
          <div className="space-y-2">
            <div data-testid="simu-question-card" className="rounded-xl bg-[#FAF8F3] p-2 border border-[#EAE5DC] text-[10px] font-semibold text-[#0B2E5A]">
              ? Identify Pin B &amp; Zn oxidation
            </div>
            <div data-testid="simu-answer-card" className="rounded-xl bg-[#F4F8FD] p-2.5 border-2 border-[#13519C] text-[10px] font-mono text-[#0B2E5A]">
              Pin B: Zinc Anode · Zn → Zn²⁺ + 2e⁻
            </div>
            <div className="rounded-xl bg-[#13519C] text-white text-center py-2 text-[11px] font-bold btn-simulated-click">
              Submit Answer 👆
            </div>
          </div>
        ),
      },
      {
        badge: 'Socratic Tier-1 Nudge',
        mastery: 76,
        examReady: false,
        haloActive: true,
        desktop: (
          <>
            <QuestionCardShell marks={4}>
              <div className="grid grid-cols-1 sm:grid-cols-12 gap-3 items-center">
                <GalvanicPlateWithPin verified={false} />
                <p className="sm:col-span-7 text-xs sm:text-sm font-medium text-[#1E2022] leading-relaxed">
                  Study the galvanic cell apparatus. Identify component <strong>B</strong> and write the oxidation half-reaction at the zinc anode.
                </p>
              </div>
            </QuestionCardShell>
            <AnswerCardShell
              statusHint="Guided Retry Active"
              appendedResponse={
                <div className="rounded-xl border border-amber-300 bg-amber-50/90 p-3 text-xs text-amber-950 space-y-1.5">
                  <div className="font-bold flex items-center gap-1.5 text-amber-900">
                    <Lightbulb className="w-3.5 h-3.5 text-[#FF9100]" />
                    Location Nudge — Inspect Pin B
                  </div>
                  <p className="text-[11px] leading-snug text-slate-800">
                    Pin B points to the inverted U-tube linking both beakers to maintain electrical neutrality via ion migration.
                  </p>
                </div>
              }
            >
              <div className="rounded-xl border-2 border-amber-400 bg-white px-3.5 py-2 font-mono text-xs text-[#0B2E5A] space-y-0.5">
                <div>
                  Pin B: <strong>Salt Bridge</strong>
                  <span className="typing-caret" />
                </div>
                <div>Zn → Zn²⁺ + 2e⁻</div>
              </div>
              <SubmitActionRow isClicking={true} label="Submit Retry" />
            </AnswerCardShell>
          </>
        ),
        mobile: (
          <div className="space-y-2">
            <div data-testid="simu-question-card" className="rounded-xl bg-[#FAF8F3] p-2 border border-[#EAE5DC] text-[10px] font-semibold text-[#0B2E5A]">
              ? Identify Pin B &amp; Zn oxidation
            </div>
            <div data-testid="simu-answer-card" className="rounded-xl bg-white p-2.5 border border-amber-300 space-y-2 text-[10px]">
              <div className="font-mono text-[#0B2E5A]">Pin B: <strong>Salt Bridge</strong><span className="typing-caret" /></div>
              <div data-testid="simu-appended-response" className="rounded-lg bg-amber-50 p-2 border border-amber-200 text-amber-950">
                <strong>Location Nudge:</strong> Inverted U-tube maintaining electrical neutrality.
              </div>
            </div>
          </div>
        ),
      },
      {
        badge: 'Verified · Companion Atlas',
        mastery: 84,
        examReady: true,
        haloActive: true,
        desktop: (
          <>
            <QuestionCardShell marks={4}>
              <div className="grid grid-cols-1 sm:grid-cols-12 gap-3 items-center">
                <GalvanicPlateWithPin verified={true} />
                <p className="sm:col-span-7 text-xs sm:text-sm font-medium text-[#1E2022] leading-relaxed">
                  Study the galvanic cell apparatus. Identify component <strong>B</strong> and write the oxidation half-reaction at the zinc anode.
                </p>
              </div>
            </QuestionCardShell>
            <AnswerCardShell
              statusHint="Guided Retry Verified"
              appendedResponse={
                <AppendedVerdictBanner
                  state="full"
                  earned={4}
                  max={4}
                  compact={true}
                  title="4 / 4 Verified After Guided Retry"
                  subcopy="Pin B (Salt Bridge) & Zn oxidation half-reaction confirmed."
                />
              }
            >
              <div className="rounded-xl border border-emerald-300 bg-emerald-50/35 px-3.5 py-2 font-mono text-xs text-[#0B2E5A]">
                Pin B: <strong>Salt Bridge</strong> · Zn(s) → Zn²⁺(aq) + 2e⁻
              </div>
            </AnswerCardShell>
          </>
        ),
        companion: (
          <div className="h-full flex flex-col justify-between gap-3">
            <div>
              <div className="flex items-center justify-between pb-2.5 border-b border-slate-100">
                <span className="inline-flex items-center gap-1.5 text-xs font-bold text-[#13519C]">
                  <Sparkles className="w-3.5 h-3.5 text-[#FF9100]" />
                  Apparatus Atlas Companion
                </span>
                <span className="text-[10px] font-mono font-bold px-2 py-0.5 rounded-full bg-emerald-50 text-emerald-700 border border-emerald-200">
                  Pin B Isolated
                </span>
              </div>

              <div className="mt-3">
                <GalvanicPlateWithPin verified={true} large={true} />
              </div>

              <div className="mt-2.5 rounded-xl border border-amber-200/90 bg-amber-50/80 p-2.5 text-[11px] text-amber-950 leading-snug">
                <span className="font-bold uppercase text-[10px] text-amber-900 block">
                  Ion Migration Mechanism
                </span>
                K⁺ ions migrate to the Cu cathode while Cl⁻ ions migrate to the Zn anode, sustaining half-cell neutrality.
              </div>
            </div>

            <div className="space-y-2 text-xs">
              <div className="p-2.5 rounded-xl bg-[#F4F8FD] border border-[#13519C]/30 flex items-center justify-between">
                <span className="font-semibold text-[#0B2E5A]">Pin B: Salt Bridge</span>
                <span className="font-mono text-[10px] font-bold text-emerald-700">✓ 2M Function</span>
              </div>
              <div className="p-2.5 rounded-xl bg-emerald-50/75 border border-emerald-200 flex items-center justify-between font-mono text-[11px]">
                <span className="font-bold text-emerald-950">Zn(s) → Zn²⁺(aq) + 2e⁻</span>
                <span className="font-sans text-[10px] font-bold text-emerald-700">✓ 2M Anode</span>
              </div>
            </div>
          </div>
        ),
        mobile: (
          <div className="space-y-2">
            <div data-testid="simu-question-card" className="rounded-xl bg-[#FAF8F3] p-2 border border-[#EAE5DC] text-[10px] font-semibold text-[#0B2E5A]">
              ? Identify Pin B &amp; Zn oxidation
            </div>
            <div data-testid="simu-answer-card" className="rounded-xl bg-white p-2.5 border border-slate-200 space-y-2 text-[10px]">
              <div className="font-mono text-emerald-900">Pin B: Salt Bridge · Zn → Zn²⁺ + 2e⁻</div>
              <div data-testid="simu-appended-response" className="rounded-xl bg-emerald-50 p-2.5 border border-emerald-300 flex justify-between items-center">
                <span className="font-bold text-emerald-950">✓ Verified After Retry</span>
                <span className="font-mono font-extrabold text-emerald-700">4 / 4</span>
              </div>
            </div>
          </div>
        ),
      },
    ],
  },
};

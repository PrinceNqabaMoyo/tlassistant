import React from 'react';

function QuestionHeader({ marks }) {
  return (
    <div className="pb-2 border-b border-slate-100 flex items-center justify-between gap-2">
      <div className="flex items-center gap-1.5">
        <span className="w-5 h-5 rounded-full bg-[#13519C] text-white inline-flex items-center justify-center text-[11px] font-extrabold">?</span>
        <span style={{ fontFamily: 'Afacad, sans-serif' }} className="font-bold text-sm text-[#13519C]">Question</span>
      </div>
      <div className="flex items-center gap-2.5">
        <div className="hidden sm:flex items-center gap-1">
          <span className="text-[10px] font-semibold text-slate-400 mr-1">Item 4</span>
          <span className="h-1.5 w-1.5 rounded-full bg-emerald-500" />
          <span className="h-1.5 w-1.5 rounded-full bg-emerald-500" />
          <span className="h-1.5 w-1.5 rounded-full bg-emerald-500" />
          <span className="h-1.5 w-3.5 rounded-full bg-[#13519C]" />
          <span className="h-1.5 w-1.5 rounded-full bg-slate-200" />
        </div>
        <span className="px-2 py-0.5 rounded-full bg-amber-50 border border-amber-200 text-amber-900 font-mono text-[10px] font-bold">
          [{marks} Marks]
        </span>
      </div>
    </div>
  );
}

function SubmitActionRow({ isClicking = false, label = 'Submit Answer' }) {
  return (
    <div className="flex items-center justify-end pt-1">
      <span className={`relative inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-[#13519C] text-white text-xs font-bold ${isClicking ? 'btn-simulated-click' : 'shadow-2xs'}`}>
        <span>{label}</span>
        {isClicking && <span className="simu-pointer text-sm leading-none" aria-hidden="true">👆</span>}
      </span>
    </div>
  );
}

function VerdictCard({ marksTotal, subtitle, yourAnswer, officialMemo }) {
  return (
    <div className="rounded-2xl border border-emerald-300 bg-emerald-50/90 p-3.5 space-y-2.5">
      <div className="flex items-center justify-between gap-3">
        <div className="flex items-center gap-2.5">
          <span className="w-8 h-8 rounded-full bg-emerald-600 text-white flex items-center justify-center font-bold text-sm shrink-0">✓</span>
          <div>
            <div style={{ fontFamily: 'Afacad, sans-serif' }} className="text-sm sm:text-base font-bold text-emerald-950 leading-tight">
              Correct! Well done, Phindile!
            </div>
            <div className="text-[11px] text-emerald-800">{subtitle}</div>
          </div>
        </div>
        <div className="px-3 py-1.5 rounded-xl bg-white border border-emerald-200 text-emerald-700 text-center shrink-0">
          <span className="block text-[9px] font-bold uppercase tracking-wider">Mark Awarded</span>
          <span className="font-mono text-sm sm:text-base font-extrabold">{marksTotal} / {marksTotal}</span>
        </div>
      </div>
      {yourAnswer && officialMemo && (
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 pt-2 border-t border-emerald-200/80 text-xs">
          <div className="bg-white rounded-xl border border-slate-200 p-2.5">
            <span className="text-[9px] font-bold uppercase tracking-wider text-slate-400 block">Your Answer</span>
            <span className="font-mono font-semibold text-slate-900">{yourAnswer}</span>
          </div>
          <div className="bg-white rounded-xl border border-slate-200 p-2.5">
            <span className="text-[9px] font-bold uppercase tracking-wider text-[#13519C] block">Correct Answer (Full Marks)</span>
            <span className="font-mono font-semibold text-emerald-800">{officialMemo}</span>
          </div>
        </div>
      )}
    </div>
  );
}

function LedgerTable({ rows, borderCls = 'border-slate-200', showMarks = false, title = 'Account' }) {
  return (
    <div className={`overflow-hidden rounded-lg border ${borderCls} text-xs bg-white`}>
      <table className="w-full text-left border-collapse">
        <thead>
          <tr className="bg-slate-50 border-b border-slate-200 text-slate-500 font-semibold text-[11px]">
            <th className="py-1.5 px-3">{title}</th>
            <th className="py-1.5 px-3 text-right">Debit (R)</th>
            <th className="py-1.5 px-3 text-right">Credit (R)</th>
            {showMarks && <th className="py-1.5 px-3 text-right">Marks</th>}
          </tr>
        </thead>
        <tbody className="divide-y divide-slate-100 font-mono text-[11px]">
          {rows.map((r) => (
            <tr key={r.acc} className={r.rowCls || ''}>
              <td className={`py-1.5 px-3 font-sans font-semibold text-[#0B2E5A] ${r.indent ? 'pl-5' : ''}`}>{r.acc}</td>
              <td className={`py-1.5 px-3 text-right ${r.drCls || 'text-slate-400'}`}>{r.dr}</td>
              <td className={`py-1.5 px-3 text-right ${r.crCls || 'text-slate-400'}`}>
                {r.cr}
                {r.caret && <span className="typing-caret" />}
              </td>
              {showMarks && <td className="py-1.5 px-3 text-right text-emerald-700 font-sans font-bold">{r.mk}</td>}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

function GalvanicPlateWithPin({ verified = false }) {
  const pinStroke = verified ? '#10B981' : '#FF9100';
  return (
    <div className="sm:col-span-6 relative rounded-xl border border-slate-200 bg-white overflow-hidden">
      <img src="/diagrams/galvanic_cell_textbook.jpg" alt="Galvanic cell apparatus diagram" className="w-full h-[155px] object-contain bg-white" />
      <svg viewBox="0 0 600 450" className="absolute inset-0 w-full h-full pointer-events-none">
        <polyline points="262,158 135,158 72,158" fill="none" stroke={pinStroke} strokeWidth="4" />
        <rect x="256" y="152" width="12" height="12" rx="6" fill={pinStroke} />
        <rect x="32" y="136" width="44" height="44" rx="22" fill={pinStroke} />
        <text x="54" y="166" textAnchor="middle" fill="#FFFFFF" fontFamily="Inter,sans-serif" fontWeight="800" fontSize="22">B</text>
      </svg>
    </div>
  );
}

export const SIMULEARN_SCENES = {
  maths: {
    eyebrow: 'Mathematics · Grade 10 · Term 1',
    heading: 'Quadratic Equations',
    mobileChip: 'Maths · Gr 10',
    marks: 4,
    beats: [
      {
        badge: '01 · Question Shown',
        mastery: 72,
        examReady: false,
        desktop: (
          <>
            <div className="rounded-xl border border-slate-200 bg-white p-3.5 shadow-2xs space-y-2.5">
              <QuestionHeader marks={4} />
              <p className="text-xs sm:text-sm text-slate-800 font-medium">
                Solve for <span className="font-mono font-bold text-[#0B2E5A]">x</span>: <span className="font-mono font-bold text-[#0B2E5A]">2x² − 5x − 3 = 0</span>
              </p>
            </div>
            <div className="rounded-xl border border-slate-200 bg-white p-3.5 shadow-2xs space-y-2.5">
              <div className="text-[10px] font-bold uppercase tracking-wider text-slate-500 font-mono border-b border-slate-100 pb-1.5">Answer</div>
              <div className="rounded-xl border-2 border-[#13519C]/30 bg-slate-50/50 px-3.5 py-3 text-xs text-slate-400 font-mono">
                <span className="typing-caret" />Enter factorisation &amp; roots...
              </div>
              <SubmitActionRow isClicking={false} />
            </div>
          </>
        ),
        mobile: (
          <>
            <div className="space-y-2.5">
              <div className="rounded-xl bg-white p-3 border border-slate-200 text-[11px]">
                <div className="flex justify-between items-center mb-1.5">
                  <span className="font-bold text-[#13519C]">? Question</span>
                  <span className="font-mono text-[10px] px-1.5 py-0.5 rounded bg-amber-50 text-amber-900 border border-amber-200">[4 Marks]</span>
                </div>
                <div className="font-semibold text-[#0B2E5A]">Solve for x: <span className="font-mono">2x² − 5x − 3 = 0</span></div>
              </div>
              <div className="rounded-xl bg-white p-3 border-2 border-[#13519C]/30 text-[11px] font-mono text-slate-400"><span className="typing-caret" />Type your working...</div>
            </div>
            <div className="rounded-xl bg-[#13519C] text-white text-center py-2 text-[11px] font-bold">Submit Answer</div>
          </>
        ),
      },
      {
        badge: '02 · Answer Typed & Submitted',
        mastery: 72,
        examReady: false,
        desktop: (
          <>
            <div className="rounded-xl border border-slate-200 bg-white p-3.5 shadow-2xs space-y-2">
              <QuestionHeader marks={4} />
              <p className="text-xs sm:text-sm text-slate-800 font-medium">
                Solve for <span className="font-mono font-bold text-[#0B2E5A]">x</span>: <span className="font-mono font-bold text-[#0B2E5A]">2x² − 5x − 3 = 0</span>
              </p>
            </div>
            <div className="rounded-xl border border-slate-200 bg-white p-3.5 shadow-2xs space-y-2">
              <div className="flex items-center justify-between border-b border-slate-100 pb-1.5">
                <span className="text-[10px] font-bold uppercase tracking-wider text-slate-500 font-mono">Answer</span>
                <span className="text-[10px] font-semibold text-[#13519C]">Phindile typing working...</span>
              </div>
              <div className="rounded-xl border-2 border-[#13519C] bg-[#F4F8FD] px-3.5 py-2.5 font-mono text-xs sm:text-sm text-[#0B2E5A] space-y-1">
                <div>(2x − 1)(x + 3) = 0</div>
                <div>x = 1/2 or x = −3<span className="typing-caret" /></div>
              </div>
              <SubmitActionRow isClicking={true} />
            </div>
          </>
        ),
        mobile: (
          <>
            <div className="space-y-2">
              <div className="rounded-xl bg-white p-2.5 border border-slate-200 text-[11px] font-semibold text-[#0B2E5A]">Solve: <span className="font-mono">2x² − 5x − 3 = 0</span></div>
              <div className="rounded-xl bg-[#F4F8FD] p-2.5 border-2 border-[#13519C] font-mono text-[11px] text-[#0B2E5A] space-y-1">
                <div>(2x − 1)(x + 3) = 0</div>
                <div>x = 1/2 or x = −3<span className="typing-caret" /></div>
              </div>
            </div>
            <div className="rounded-xl bg-[#13519C] text-white text-center py-2 text-[11px] font-bold btn-simulated-click">Submit Answer 👆</div>
          </>
        ),
      },
      {
        badge: '03 · Guided Hint & Part Credit',
        mastery: 74,
        examReady: false,
        desktop: (
          <>
            <div className="rounded-xl border border-amber-300 bg-amber-50/90 p-3.5 space-y-2">
              <div className="flex items-center justify-between gap-2">
                <div style={{ fontFamily: 'Afacad, sans-serif' }} className="text-sm font-bold text-amber-950">Practice Guided Retry · 2 / 4 Method Follow-Through</div>
                <span className="px-2.5 py-0.5 rounded-lg bg-white border border-amber-200 font-mono text-xs font-extrabold text-amber-800">2 / 4 [CA]</span>
              </div>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 font-mono text-xs">
                <div className="rounded-lg bg-white border border-amber-200 px-3 py-2 flex justify-between"><span className="text-amber-950">(2x − 1)(x + 3) = 0</span><span className="font-sans font-bold text-rose-700 text-[11px]">✗ 0M sign slip</span></div>
                <div className="rounded-lg bg-white border border-emerald-200 px-3 py-2 flex justify-between"><span className="text-[#0B2E5A]">x = 1/2 or x = −3</span><span className="font-sans font-bold text-emerald-700 text-[11px]">✓ 2CA credited</span></div>
              </div>
            </div>
            <div className="rounded-xl border border-[#13519C]/25 bg-[#F4F8FD] px-3.5 py-3 text-xs text-slate-700 flex flex-wrap items-center justify-between gap-2">
              <span><strong className="text-[#13519C]">💡 Guided Hint (Tier 1):</strong> Expand your brackets: <span className="font-mono">(2x)(+3) + (−1)(x) = +5x</span>, not <span className="font-mono">−5x</span>. Swap the signs and resubmit.</span>
              <span className="px-3 py-1 rounded-lg bg-white border border-[#13519C]/30 text-[#13519C] font-bold text-[11px]">Retry Active</span>
            </div>
          </>
        ),
        mobile: (
          <>
            <div className="space-y-2">
              <div className="rounded-xl bg-amber-50 p-2.5 border border-amber-300 text-[10px]">
                <div className="font-bold text-amber-900">Guided Retry · 2/4 [CA]</div>
                <div className="font-mono text-amber-950 mt-0.5">✗ (2x − 1)(x + 3) = 0</div>
                <div className="text-emerald-700 font-bold mt-0.5">✓ Roots credited [2CA]</div>
              </div>
              <div className="rounded-xl bg-[#F4F8FD] p-2.5 border border-[#13519C]/25 text-[10px] text-slate-700"><strong className="text-[#13519C]">💡 Hint:</strong> Middle term gives <span className="font-mono">+5x</span>. Swap signs for <span className="font-mono">−5x</span>.</div>
            </div>
            <div className="rounded-xl bg-[#FF9100] text-white text-center py-2 text-[11px] font-bold">Edit &amp; Resubmit</div>
          </>
        ),
      },
      {
        badge: '04 · Corrected & Resubmitted',
        mastery: 74,
        examReady: false,
        desktop: (
          <>
            <div className="rounded-xl border border-slate-200 bg-white p-3.5 shadow-2xs space-y-2">
              <QuestionHeader marks={4} />
              <p className="text-xs sm:text-sm text-slate-800 font-medium">Solve for <span className="font-mono font-bold text-[#0B2E5A]">x</span>: <span className="font-mono font-bold text-[#0B2E5A]">2x² − 5x − 3 = 0</span></p>
            </div>
            <div className="rounded-xl border border-slate-200 bg-white p-3.5 shadow-2xs space-y-2">
              <div className="flex items-center justify-between border-b border-slate-100 pb-1.5">
                <span className="text-[10px] font-bold uppercase tracking-wider text-slate-500 font-mono">Answer (Revised)</span>
                <span className="text-[10px] font-semibold text-emerald-700">Signs corrected → Clicking Submit</span>
              </div>
              <div className="rounded-xl border-2 border-emerald-400 bg-emerald-50/30 px-3.5 py-2.5 font-mono text-xs sm:text-sm text-[#0B2E5A] space-y-1">
                <div>(2x + 1)(x − 3) = 0</div>
                <div>x = −1/2 or x = 3<span className="typing-caret" /></div>
              </div>
              <SubmitActionRow isClicking={true} />
            </div>
          </>
        ),
        mobile: (
          <>
            <div className="space-y-2">
              <div className="rounded-xl bg-white p-2.5 border border-slate-200 text-[11px] font-semibold text-[#0B2E5A]">Solve: <span className="font-mono">2x² − 5x − 3 = 0</span></div>
              <div className="rounded-xl bg-emerald-50/40 p-2.5 border-2 border-emerald-400 font-mono text-[11px] text-[#0B2E5A] space-y-1">
                <div>(2x + 1)(x − 3) = 0</div>
                <div>x = −1/2 or x = 3<span className="typing-caret" /></div>
              </div>
            </div>
            <div className="rounded-xl bg-[#13519C] text-white text-center py-2 text-[11px] font-bold btn-simulated-click">Submit Answer 👆</div>
          </>
        ),
      },
      {
        badge: '05 · Full Verdict & Memo',
        mastery: 82,
        examReady: true,
        desktop: (
          <>
            <VerdictCard marksTotal={4} subtitle="Full marks achieved — accurate factorisation and verified roots." yourAnswer="x = −1/2 or x = 3" officialMemo="(2x + 1)(x − 3) = 0 ⇒ x = −1/2 ; x = 3" />
            <div className="rounded-xl border border-slate-200 bg-white p-3 space-y-1.5 text-xs">
              <div className="flex justify-between items-center text-[10px] font-bold uppercase tracking-wider text-slate-600">
                <span>Official Worked Memorandum</span>
                <span className="font-mono text-emerald-700">✓ 2M + ✓ 2A = 4/4</span>
              </div>
              <div className="font-mono text-[11px] text-slate-700 flex flex-wrap gap-x-4 gap-y-1">
                <span>Step 1: (2x + 1)(x − 3) = 0 <strong className="text-emerald-700">[✓ 2M]</strong></span>
                <span>Step 2: x = −1/2 or x = 3 <strong className="text-emerald-700">[✓ 2A]</strong></span>
              </div>
            </div>
          </>
        ),
        mobile: (
          <>
            <div className="space-y-2">
              <div className="rounded-xl bg-emerald-50 p-2.5 border border-emerald-300 text-[11px]">
                <div className="flex justify-between items-center"><span className="font-bold text-emerald-900">✓ Well done, Phindile!</span><span className="font-mono font-extrabold text-emerald-700 bg-white px-2 py-0.5 rounded border border-emerald-200">4 / 4</span></div>
                <div className="font-mono text-[10px] text-slate-800 mt-1.5 bg-white p-2 rounded-lg border border-slate-200">✓ (2x + 1)(x − 3) = 0 [2M]<br />✓ x = −1/2 or x = 3 [2A]</div>
              </div>
              <div className="rounded-xl bg-white p-2 border border-slate-200 text-[10px] flex justify-between font-semibold text-slate-600"><span>Inline Mastery Updated</span><span className="font-mono text-emerald-700 font-bold">82% • Exam Ready</span></div>
            </div>
            <div className="rounded-xl bg-emerald-600 text-white text-center py-2 text-[11px] font-bold">Next Question →</div>
          </>
        ),
      },
    ],
  },

  accounting: {
    eyebrow: 'Accounting · Grade 10 · General Journal',
    heading: '2D Ledger & 15% Inclusive VAT',
    mobileChip: 'Accounting · Gr 10',
    marks: 5,
    beats: [
      {
        badge: '01 · Question Shown',
        mastery: 76,
        examReady: false,
        desktop: (
          <>
            <div className="rounded-xl border border-slate-200 bg-white p-3.5 shadow-2xs space-y-2">
              <QuestionHeader marks={5} />
              <p className="text-xs sm:text-sm text-slate-800 font-medium">Record cash sales receipt of <span className="font-mono font-bold text-[#0B2E5A]">R2 300,00</span> (inclusive of 15% VAT) in the ledger below.</p>
            </div>
            <div className="rounded-xl border border-slate-200 bg-white p-3.5 shadow-2xs space-y-2">
              <LedgerTable rows={[
                { acc: 'Bank', dr: '0,00', cr: '—' },
                { acc: 'Sales', indent: true, dr: '—', cr: '0,00', caret: true },
                { acc: 'Output VAT', indent: true, dr: '—', cr: '0,00' },
              ]} />
              <SubmitActionRow isClicking={false} />
            </div>
          </>
        ),
        mobile: (
          <>
            <div className="space-y-2">
              <div className="rounded-xl bg-white p-2.5 border border-slate-200 text-[11px]"><div className="flex justify-between mb-1"><span className="font-bold text-[#13519C]">? Question</span><span className="font-mono text-[10px] text-amber-900">[5 Marks]</span></div><div className="text-[#0B2E5A] font-semibold">Cash sales R2 300,00 (incl. 15% VAT)</div></div>
              <div className="rounded-xl bg-white p-2.5 border border-slate-200 font-mono text-[10px] text-slate-400 space-y-1">
                <div className="flex justify-between"><span>Dr Bank</span><span>—</span></div>
                <div className="flex justify-between"><span>Cr Sales</span><span><span className="typing-caret" />—</span></div>
                <div className="flex justify-between"><span>Cr Output VAT</span><span>—</span></div>
              </div>
            </div>
            <div className="rounded-xl bg-[#13519C] text-white text-center py-2 text-[11px] font-bold">Submit Answer</div>
          </>
        ),
      },
      {
        badge: '02 · Ledger Typed & Submitted',
        mastery: 76,
        examReady: false,
        desktop: (
          <>
            <div className="rounded-xl border border-slate-200 bg-white p-3.5 shadow-2xs space-y-2">
              <QuestionHeader marks={5} />
              <p className="text-xs sm:text-sm text-slate-800 font-medium">Record cash sales receipt of <span className="font-mono font-bold text-[#0B2E5A]">R2 300,00</span> (inclusive of 15% VAT).</p>
            </div>
            <div className="rounded-xl border border-slate-200 bg-white p-3.5 shadow-2xs space-y-2">
              <LedgerTable borderCls="border-2 border-[#13519C]/50" rows={[
                { acc: 'Bank', dr: '2 300,00', cr: '—', drCls: 'font-semibold text-slate-800' },
                { acc: 'Sales', indent: true, rowCls: 'bg-[#F4F8FD]', dr: '—', cr: '1 955,00', crCls: 'font-bold text-[#0B2E5A]' },
                { acc: 'Output VAT', indent: true, rowCls: 'bg-[#F4F8FD]', dr: '—', cr: '345,00', crCls: 'font-bold text-[#0B2E5A]', caret: true },
              ]} />
              <SubmitActionRow isClicking={true} />
            </div>
          </>
        ),
        mobile: (
          <>
            <div className="rounded-xl bg-white p-2.5 border-2 border-[#13519C] text-[10px] font-mono space-y-1">
              <div className="flex justify-between"><span>Dr Bank</span><span>2 300,00</span></div>
              <div className="flex justify-between text-[#13519C] font-bold"><span>Cr Sales</span><span>1 955,00</span></div>
              <div className="flex justify-between text-[#13519C] font-bold"><span>Cr Output VAT</span><span>345,00<span className="typing-caret" /></span></div>
            </div>
            <div className="rounded-xl bg-[#13519C] text-white text-center py-2 text-[11px] font-bold btn-simulated-click">Submit Answer 👆</div>
          </>
        ),
      },
      {
        badge: '03 · Cell Hint & Retry',
        mastery: 78,
        examReady: false,
        desktop: (
          <>
            <div className="rounded-xl border border-amber-300 bg-amber-50/90 p-3.5 space-y-2 text-xs">
              <div className="flex justify-between items-center"><span style={{ fontFamily: 'Afacad, sans-serif' }} className="text-sm font-bold text-amber-950">Practice Guided Retry · Bank Credited [1/5]</span><span className="px-2.5 py-0.5 rounded-lg bg-white border border-amber-200 font-mono font-extrabold text-amber-800">1 / 5</span></div>
              <p className="text-amber-900">✓ <strong>Dr Bank R2 300,00</strong> [1A] correct. ✗ <strong>Sales &amp; Output VAT</strong> used 15/100 instead of inclusive 15/115.</p>
            </div>
            <div className="rounded-xl border border-[#13519C]/25 bg-[#F4F8FD] px-3.5 py-3 text-xs text-slate-700"><strong className="text-[#13519C]">💡 Cell-Level Hint:</strong> R2 300,00 already includes 15% VAT (<span className="font-mono font-bold">= 115%</span>). Multiply by <span className="font-mono font-bold">100/115</span> for Sales and <span className="font-mono font-bold">15/115</span> for Output VAT.</div>
          </>
        ),
        mobile: (
          <>
            <div className="space-y-2">
              <div className="rounded-xl bg-amber-50 p-2.5 border border-amber-300 text-[10px] text-amber-950"><strong>1/5 Credited:</strong> Dr Bank R2 300 ✓, but VAT used 15/100 instead of 15/115.</div>
              <div className="rounded-xl bg-[#F4F8FD] p-2.5 border border-[#13519C]/25 text-[10px] text-slate-700"><strong className="text-[#13519C]">💡 Hint:</strong> Divide R2 300 by <span className="font-mono font-bold">115</span> first!</div>
            </div>
            <div className="rounded-xl bg-[#FF9100] text-white text-center py-2 text-[11px] font-bold">Fix Ledger Cells</div>
          </>
        ),
      },
      {
        badge: '04 · Revised & Resubmitted',
        mastery: 78,
        examReady: false,
        desktop: (
          <>
            <div className="rounded-xl border border-slate-200 bg-white p-3.5 shadow-2xs space-y-2">
              <QuestionHeader marks={5} />
              <p className="text-xs sm:text-sm text-slate-800 font-medium">Record cash sales receipt of <span className="font-mono font-bold text-[#0B2E5A]">R2 300,00</span> (inclusive of 15% VAT).</p>
            </div>
            <div className="rounded-xl border border-slate-200 bg-white p-3.5 shadow-2xs space-y-2">
              <LedgerTable borderCls="border-2 border-emerald-400" rows={[
                { acc: 'Bank', dr: '2 300,00', cr: '—', drCls: 'font-semibold text-slate-800' },
                { acc: 'Sales', indent: true, rowCls: 'bg-emerald-50/40', dr: '—', cr: '2 000,00', crCls: 'font-bold text-emerald-800' },
                { acc: 'Output VAT', indent: true, rowCls: 'bg-emerald-50/40', dr: '—', cr: '300,00', crCls: 'font-bold text-emerald-800', caret: true },
              ]} />
              <SubmitActionRow isClicking={true} />
            </div>
          </>
        ),
        mobile: (
          <>
            <div className="rounded-xl bg-emerald-50/40 p-2.5 border-2 border-emerald-400 text-[10px] font-mono space-y-1">
              <div className="flex justify-between"><span>Dr Bank</span><span>2 300,00</span></div>
              <div className="flex justify-between text-emerald-800 font-bold"><span>Cr Sales</span><span>2 000,00</span></div>
              <div className="flex justify-between text-emerald-800 font-bold"><span>Cr Output VAT</span><span>300,00<span className="typing-caret" /></span></div>
            </div>
            <div className="rounded-xl bg-[#13519C] text-white text-center py-2 text-[11px] font-bold btn-simulated-click">Submit Answer 👆</div>
          </>
        ),
      },
      {
        badge: '05 · Full Verdict & Ledger Memo',
        mastery: 86,
        examReady: true,
        desktop: (
          <>
            <VerdictCard marksTotal={5} subtitle="Double-entry ledger balanced (R2 300,00) & inclusive VAT verified." />
            <LedgerTable showMarks={true} title="Official Worked Memorandum" rows={[
              { acc: 'Bank', dr: '2 300,00', cr: '—', drCls: 'text-slate-800', mk: '✓ 1A' },
              { acc: 'Sales (2 300 × 100/115)', indent: true, dr: '—', cr: '2 000,00', crCls: 'font-bold text-emerald-800', mk: '✓ 2M' },
              { acc: 'Output VAT (2 300 × 15/115)', indent: true, dr: '—', cr: '300,00', crCls: 'font-bold text-emerald-800', mk: '✓ 2M' },
            ]} />
          </>
        ),
        mobile: (
          <>
            <div className="space-y-2">
              <div className="rounded-xl bg-emerald-50 p-2.5 border border-emerald-300 text-[11px]">
                <div className="flex justify-between"><span className="font-bold text-emerald-900">✓ Well done, Phindile!</span><span className="font-mono font-extrabold text-emerald-700">5 / 5</span></div>
                <div className="font-mono text-[10px] mt-1">Cr Sales: 2 000,00 [✓ 2M]<br />Cr Output VAT: 300,00 [✓ 2M]</div>
              </div>
              <div className="rounded-xl bg-white p-2 border border-slate-200 text-[10px] text-slate-600">In-App Parent Inbox updated: <strong>86% Mastery</strong></div>
            </div>
            <div className="rounded-xl bg-emerald-600 text-white text-center py-2 text-[11px] font-bold">Next Question →</div>
          </>
        ),
      },
    ],
  },

  sciences: {
    eyebrow: 'Physical Sciences · Grade 12 · Electrochemistry',
    heading: 'Galvanic Cell Diagram Plate',
    mobileChip: 'Physics · Gr 12',
    marks: 4,
    beats: [
      {
        badge: '01 · Question & Plate Shown',
        mastery: 74,
        examReady: false,
        desktop: (
          <div className="rounded-xl border border-slate-200 bg-white p-3.5 shadow-2xs space-y-2.5">
            <QuestionHeader marks={4} />
            <div className="grid grid-cols-1 sm:grid-cols-12 gap-3 items-center">
              <GalvanicPlateWithPin verified={false} />
              <div className="sm:col-span-6 space-y-2 text-xs">
                <p className="font-medium text-slate-800">Identify component <strong>B</strong> and write the oxidation half-reaction at the zinc anode.</p>
                <div className="rounded-lg border-2 border-[#13519C]/30 bg-slate-50 px-3 py-2 font-mono text-[11px] text-slate-400"><span className="typing-caret" />Enter Pin B &amp; half-reaction...</div>
                <SubmitActionRow isClicking={false} />
              </div>
            </div>
          </div>
        ),
        mobile: (
          <>
            <div className="space-y-2">
              <div className="rounded-xl bg-white p-2 border border-slate-200"><img src="/diagrams/galvanic_cell_textbook.jpg" alt="Galvanic cell mobile view" className="w-full h-24 object-contain" /></div>
              <div className="rounded-xl bg-white p-2.5 border border-[#13519C]/30 text-[10px] font-mono text-slate-400"><span className="typing-caret" />Identify component B...</div>
            </div>
            <div className="rounded-xl bg-[#13519C] text-white text-center py-2 text-[11px] font-bold">Submit Answer</div>
          </>
        ),
      },
      {
        badge: '02 · Answer Typed & Submitted',
        mastery: 74,
        examReady: false,
        desktop: (
          <div className="rounded-xl border border-slate-200 bg-white p-3.5 shadow-2xs space-y-2.5">
            <QuestionHeader marks={4} />
            <div className="grid grid-cols-1 sm:grid-cols-12 gap-3 items-center">
              <GalvanicPlateWithPin verified={false} />
              <div className="sm:col-span-6 space-y-2 text-xs">
                <span className="text-[10px] font-semibold text-[#13519C]">Phindile typing working...</span>
                <div className="rounded-lg border-2 border-[#13519C] bg-[#F4F8FD] px-3 py-2 font-mono text-[11px] text-[#0B2E5A] space-y-1">
                  <div>Pin B: <strong>Zinc Anode</strong></div>
                  <div>Zn → Zn²⁺ + 2e⁻<span className="typing-caret" /></div>
                </div>
                <SubmitActionRow isClicking={true} />
              </div>
            </div>
          </div>
        ),
        mobile: (
          <>
            <div className="space-y-2">
              <div className="rounded-xl bg-white p-2 border border-slate-200"><img src="/diagrams/galvanic_cell_textbook.jpg" alt="Galvanic cell mobile view" className="w-full h-24 object-contain" /></div>
              <div className="rounded-xl bg-[#F4F8FD] p-2.5 border-2 border-[#13519C] text-[10px] font-mono text-[#0B2E5A]">Pin B: Zinc Anode · Zn → Zn²⁺ + 2e⁻<span className="typing-caret" /></div>
            </div>
            <div className="rounded-xl bg-[#13519C] text-white text-center py-2 text-[11px] font-bold btn-simulated-click">Submit Answer 👆</div>
          </>
        ),
      },
      {
        badge: '03 · Pin Hint & Part Credit',
        mastery: 76,
        examReady: false,
        desktop: (
          <>
            <div className="rounded-xl border border-amber-300 bg-amber-50/90 p-3.5 space-y-1.5 text-xs">
              <div className="flex justify-between items-center"><span style={{ fontFamily: 'Afacad, sans-serif' }} className="text-sm font-bold text-amber-950">Practice Guided Retry · Half-Reaction Credited [2/4]</span><span className="px-2.5 py-0.5 rounded-lg bg-white border border-amber-200 font-mono font-extrabold text-amber-800">2 / 4</span></div>
              <p className="text-amber-900">✓ <strong>Zn → Zn²⁺ + 2e⁻</strong> [2M] correct. ✗ <strong>Pin B</strong> points to the inverted U-tube linking both half-cells.</p>
            </div>
            <div className="rounded-xl border border-[#13519C]/25 bg-[#F4F8FD] px-3.5 py-3 text-xs text-slate-700"><strong className="text-[#13519C]">💡 Guided Hint:</strong> Which component completes the internal circuit and maintains electrical neutrality via ion migration?</div>
          </>
        ),
        mobile: (
          <>
            <div className="space-y-2">
              <div className="rounded-xl bg-amber-50 p-2.5 border border-amber-300 text-[10px] text-amber-950"><strong>2/4 Credited:</strong> Half-reaction ✓ [2M], Pin B is the inverted U-tube.</div>
              <div className="rounded-xl bg-[#F4F8FD] p-2.5 border border-[#13519C]/25 text-[10px] text-slate-700"><strong className="text-[#13519C]">💡 Hint:</strong> Maintains electrical neutrality between half-cells.</div>
            </div>
            <div className="rounded-xl bg-[#FF9100] text-white text-center py-2 text-[11px] font-bold">Fix Pin B</div>
          </>
        ),
      },
      {
        badge: '04 · Revised & Resubmitted',
        mastery: 76,
        examReady: false,
        desktop: (
          <div className="rounded-xl border border-slate-200 bg-white p-3.5 shadow-2xs space-y-2.5">
            <QuestionHeader marks={4} />
            <div className="grid grid-cols-1 sm:grid-cols-12 gap-3 items-center">
              <GalvanicPlateWithPin verified={true} />
              <div className="sm:col-span-6 space-y-2 text-xs">
                <div className="rounded-lg border-2 border-emerald-400 bg-emerald-50/30 px-3 py-2 font-mono text-[11px] text-[#0B2E5A] space-y-1">
                  <div>Pin B: <strong>Salt Bridge</strong></div>
                  <div>Zn → Zn²⁺ + 2e⁻<span className="typing-caret" /></div>
                </div>
                <SubmitActionRow isClicking={true} />
              </div>
            </div>
          </div>
        ),
        mobile: (
          <>
            <div className="rounded-xl bg-emerald-50/40 p-2.5 border-2 border-emerald-400 text-[10px] font-mono text-[#0B2E5A] space-y-1">
              <div>Pin B: <strong>Salt Bridge</strong><span className="typing-caret" /></div>
              <div>Anode: Zn → Zn²⁺ + 2e⁻</div>
            </div>
            <div className="rounded-xl bg-[#13519C] text-white text-center py-2 text-[11px] font-bold btn-simulated-click">Submit Answer 👆</div>
          </>
        ),
      },
      {
        badge: '05 · Full Verdict & Memo',
        mastery: 84,
        examReady: true,
        desktop: (
          <>
            <VerdictCard marksTotal={4} subtitle="Diagram label & oxidation half-reaction verified with full marks." yourAnswer="Pin B: Salt Bridge · Zn → Zn²⁺ + 2e⁻" officialMemo="✓ Salt Bridge [2M] · ✓ Zn → Zn²⁺ + 2e⁻ [2M]" />
            <div className="rounded-xl border border-slate-200 bg-white p-3 flex justify-between items-center text-[10px] font-bold uppercase tracking-wider text-slate-600">
              <span>Official Worked Memorandum</span>
              <span className="font-mono text-emerald-700">✓ 2M + ✓ 2M = 4/4</span>
            </div>
          </>
        ),
        mobile: (
          <>
            <div className="rounded-xl bg-emerald-50 p-2.5 border border-emerald-300 text-[11px]">
              <div className="flex justify-between"><span className="font-bold text-emerald-900">✓ Well done, Phindile!</span><span className="font-mono font-extrabold text-emerald-700">4 / 4</span></div>
              <div className="font-mono text-[10px] mt-1">✓ Salt Bridge [2M]<br />✓ Zn → Zn²⁺ + 2e⁻ [2M]</div>
            </div>
            <div className="rounded-xl bg-emerald-600 text-white text-center py-2 text-[11px] font-bold">Next Question →</div>
          </>
        ),
      },
    ],
  },
};

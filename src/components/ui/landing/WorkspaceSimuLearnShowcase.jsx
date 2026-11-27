import React, { useState, useEffect } from 'react';
import { HOW_IT_WORKS } from '../../../app/constants/landingCopy';
import { SIMULEARN_SCENES } from './simuLearnScenesData';

const SUBJECT_ORDER = ['maths', 'accounting', 'sciences'];
const BEAT_DURATIONS = [2800, 3200, 3800, 3100, 4600];

const BEAT_PILLS = [
  { label: '01 · Question Shown', barColor: 'bg-[#13519C]' },
  { label: '02 · Type & Submit', barColor: 'bg-[#FF9100]' },
  { label: '03 · Guided Hint', barColor: 'bg-amber-500' },
  { label: '04 · Fix & Submit', barColor: 'bg-[#13519C]' },
  { label: '05 · Verdict & Memo', barColor: 'bg-emerald-600' },
];

function FundileCapMark({ className = 'h-5 w-5 shrink-0' }) {
  return (
    <svg className={className} viewBox="112 15 690 710" aria-hidden="true">
      <g transform="translate(23, -76)">
        <g transform="translate(150, 101.77) scale(0.75)">
          <path fill="#FF9100" d="M281.1,82.43 C296.86,82.43 312.14,82.43 327.59,82.43 C327.59,101.16 327.59,119.22 327.59,137.6 C309.23,137.6 291.15,137.6 272.61,137.6 C272.61,119.53 272.61,101.48 272.61,82.43 C275.16,82.43 277.89,82.43 281.1,82.43 z" />
          <path fill="#FF9100" d="M234.05,135.07 C224.75,148.07 215.64,160.77 206.22,173.92 C191.14,163.06 176.35,152.4 161.1,141.42 C171.9,126.3 182.4,111.58 193.22,96.42 C208.47,107.13 223.38,117.6 238.76,128.4 C237.08,130.78 235.67,132.77 234.05,135.07 z" />
          <path fill="#FF9100" d="M287.32,233.17 C273.01,244.05 258.97,254.69 244.46,265.68 C233.28,250.87 222.31,236.35 211.03,221.42 C225.9,210.16 240.32,199.26 254.99,188.15 C256.06,189.31 257,190.18 257.76,191.18 C267.1,203.51 276.45,215.84 285.69,228.24 C286.66,229.55 286.97,231.35 287.32,233.17 z" />
        </g>
        <path fill="#FF9100" d="M346.62,323.6 C390.89,300.1 434.83,276.78 478.82,253.54 C490.31,247.46 502.07,242.26 515.59,242.89 C526.84,243.41 536.96,247.46 546.63,252.59 C605.09,283.63 663.47,314.81 721.83,346.02 C741.28,356.42 760.67,366.93 779.92,377.69 C788.85,382.67 793.58,390.35 793.15,401.03 C792.94,406.18 790.98,410.27 786.95,412.87 C776.93,419.34 766.8,425.69 756.38,431.5 C715.83,454.13 675.13,476.49 634.53,499.02 C603.92,516.01 573.58,533.47 542.69,549.94 C534.28,554.42 524.52,557.46 515.06,558.65 C504.62,559.96 494.44,555.73 485.24,550.67 C439.17,525.31 393.26,499.67 347.24,474.22 C315.02,456.4 282.72,438.73 250.48,420.95 C247.58,419.35 244.92,417.31 242.05,415.64 C228.02,407.5 231.54,389.72 240.16,382.43 C245.3,378.08 251.26,374.56 257.21,371.35 C286.84,355.38 316.6,339.63 346.62,323.6 M509.62,444.23 C512.3,444.12 515.46,444.9 517.58,443.76 C540.8,431.3 563.87,418.58 586.95,405.86 C591.37,403.42 591.3,401.42 586.82,398.97 C563.99,386.51 541.12,374.13 518.33,361.6 C514.57,359.53 511.39,359.63 507.63,361.71 C485.3,374.06 462.85,386.19 440.5,398.51 C438.78,399.45 437.54,401.13 436.08,402.54 C437.66,403.88 439.06,405.54 440.84,406.51 C463.5,418.99 486.21,431.35 509.62,444.09 z" />
        <path fill="#FF9100" d="M530.9,583.96 C579,555.74 626.74,527.63 675.1,499.15 C675.1,501.25 675.08,502.83 675.1,504.41 C675.43,530.05 676.44,555.7 675.9,581.32 C675.42,604.06 666.36,623.66 648.65,638.33 C640.26,645.29 630.89,651.14 621.66,657 C611.02,663.77 600.03,669.98 589.22,676.47 C573.77,685.74 558.46,695.24 542.89,704.3 C525.29,714.55 506.85,716.31 488.17,707.57 C473.86,700.87 459.91,693.42 445.76,686.4 C421.36,674.28 396.83,662.4 372.52,650.11 C349.41,638.43 333.34,620.74 327.67,594.87 C326.4,589.09 325.42,583.1 325.41,577.2 C325.38,546.21 325.7,515.23 325.92,484.24 C325.92,483.96 326.12,483.68 326.39,482.97 C337.2,489.21 347.93,495.41 358.67,501.6 C406.11,528.96 453.52,556.4 501.08,583.56 C505.77,586.24 511.4,588.45 516.67,588.62 C521.24,588.77 525.91,585.72 530.9,583.96 z" />
        <path fill="#FF9100" d="M727.1,542 C727.1,554.66 727.26,566.83 727.01,578.98 C726.94,582.51 727.96,584.63 730.76,586.84 C745.06,598.08 747.52,617.17 735.44,629.11 C730.77,633.72 731.14,637.14 732.93,642.27 C738.05,656.96 742.82,671.77 747.69,686.55 C751.6,698.43 748.01,705.66 735.84,709.08 C723.17,712.64 710.22,711.73 697.41,709.85 C692,709.06 687.83,705.64 684.93,700.72 C682.41,696.45 682.67,692.28 684.19,687.84 C689.84,671.26 695.34,654.64 701.08,638.1 C702.14,635.06 701.91,633.28 699.29,630.96 C686.05,619.19 687.09,598.85 701.53,587.56 C704.63,585.14 705.65,582.68 705.63,578.86 C705.45,553.04 705.45,527.21 705.56,501.39 C705.58,498.35 706.09,495.09 707.28,492.33 C709.39,487.47 715.05,484.74 719.24,485.86 C724.02,487.16 727.05,491.55 727.07,497.52 C727.12,512.18 727.1,526.84 727.1,542 z" />
      </g>
    </svg>
  );
}

export default function WorkspaceSimuLearnShowcase() {
  const [subject, setSubject] = useState('maths');
  const [beatIdx, setBeatIdx] = useState(0);
  const [isPlaying, setIsPlaying] = useState(true);
  const [deviceMode, setDeviceMode] = useState('both'); // 'both' | 'desktop' | 'mobile'

  useEffect(() => {
    if (!isPlaying) return undefined;
    const timer = setTimeout(() => {
      if (beatIdx < 4) {
        setBeatIdx((b) => b + 1);
      } else {
        setBeatIdx(0);
        setSubject((curr) => {
          const nextIdx = (SUBJECT_ORDER.indexOf(curr) + 1) % SUBJECT_ORDER.length;
          return SUBJECT_ORDER[nextIdx];
        });
      }
    }, BEAT_DURATIONS[beatIdx]);
    return () => clearTimeout(timer);
  }, [isPlaying, beatIdx, subject]);

  const scene = SIMULEARN_SCENES[subject];
  const activeBeat = scene.beats[beatIdx];

  const handleSelectSubject = (subj) => {
    setSubject(subj);
    setBeatIdx(0);
  };

  return (
    <div data-testid="workspace-simulearn-showcase" className="max-w-6xl mx-auto">
      {/* Section Header */}
      <div className="text-center max-w-3xl mx-auto">
        <p className="text-xs sm:text-sm font-semibold uppercase tracking-[0.18em] text-[#13519C]">
          {HOW_IT_WORKS.eyebrow}
        </p>
        <h2
          style={{ fontFamily: 'Afacad, sans-serif' }}
          className="mt-3 text-4xl sm:text-5xl font-bold tracking-tight text-[#0B2E5A] leading-[1.08]"
        >
          {HOW_IT_WORKS.titleLead}
          <br />
          <span className="text-brand-gradient">{HOW_IT_WORKS.titleHighlight}</span>
        </h2>
        <p className="mt-3.5 text-sm sm:text-base text-slate-500 max-w-2xl mx-auto">
          {HOW_IT_WORKS.subtitle}
        </p>
      </div>

      {/* Control Row: Subject Pills + Viewport Toggle + Play/Pause */}
      <div className="mt-8 flex flex-col md:flex-row items-center justify-between gap-3 max-w-5xl mx-auto">
        <div className="flex flex-wrap items-center justify-center gap-2">
          {[
            { id: 'maths', label: 'Mathematics', dot: 'bg-[#93C5FD]' },
            { id: 'accounting', label: 'Accounting (2D Ledger)', dot: 'bg-[#047857]' },
            { id: 'sciences', label: 'Physical Sciences (Diagram)', dot: 'bg-[#0E7490]' },
          ].map((item) => {
            const active = subject === item.id;
            return (
              <button
                key={item.id}
                type="button"
                data-testid={`simu-subj-${item.id}`}
                onClick={() => handleSelectSubject(item.id)}
                className={`inline-flex items-center gap-2 px-4 py-2 rounded-full text-xs sm:text-sm font-semibold transition cursor-pointer ${
                  active
                    ? 'bg-[#13519C] text-white shadow-sm'
                    : 'bg-white text-slate-600 border border-slate-200 hover:border-[#13519C]/40'
                }`}
              >
                <span className={`w-2 h-2 rounded-full ${item.dot}`} />
                <span>{item.label}</span>
              </button>
            );
          })}
        </div>

        <div className="flex items-center gap-2">
          <div className="inline-flex items-center p-1 rounded-full bg-slate-100/90 border border-slate-200/80 text-xs font-semibold">
            {[
              { id: 'both', label: 'Both' },
              { id: 'desktop', label: 'Desktop' },
              { id: 'mobile', label: 'Mobile' },
            ].map((mode) => (
              <button
                key={mode.id}
                type="button"
                data-testid={`simu-dev-${mode.id}`}
                onClick={() => setDeviceMode(mode.id)}
                className={`px-3 py-1.5 rounded-full transition cursor-pointer ${
                  deviceMode === mode.id
                    ? 'bg-white text-[#13519C] shadow-xs'
                    : 'text-slate-500 hover:text-[#13519C]'
                }`}
              >
                {mode.label}
              </button>
            ))}
          </div>

          <button
            type="button"
            data-testid="simu-play-toggle"
            onClick={() => setIsPlaying((p) => !p)}
            className="shrink-0 inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full border border-slate-200 bg-white hover:bg-[#F4F8FD] text-xs font-bold text-[#13519C] transition cursor-pointer"
            aria-label="Pause or play SimuLearn walkthrough"
          >
            <span>{isPlaying ? '⏸' : '▶'}</span>
            <span className="hidden sm:inline">{isPlaying ? 'Pause' : 'Play'}</span>
          </button>
        </div>
      </div>

      {/* Dual-Device Stage: Desktop UniversalWorkspace + Synced Mobile WebAPK */}
      <div className="mt-5 relative grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
        {deviceMode !== 'mobile' && (
          <div
            data-testid="simu-desktop-shell"
            className={`${
              deviceMode === 'both' ? 'lg:col-span-9' : 'lg:col-span-12'
            } rounded-[26px] border border-slate-200/90 bg-white shadow-[0_30px_80px_-32px_rgba(11,46,90,0.22)] overflow-hidden transition-all duration-300`}
          >
            <div className="px-4 py-2.5 bg-slate-50/90 border-b border-slate-200/80 flex items-center justify-between gap-3">
              <div className="flex items-center gap-2">
                <span className="w-2.5 h-2.5 rounded-full bg-rose-400/80" />
                <span className="w-2.5 h-2.5 rounded-full bg-amber-400/80" />
                <span className="w-2.5 h-2.5 rounded-full bg-emerald-400/80" />
                <span className="ml-2 text-[11px] font-semibold text-slate-400 hidden sm:inline">
                  app.fundile.co.za · Question Workspace
                </span>
              </div>
              <div className="flex items-center gap-2 text-[11px] font-semibold">
                <span className="px-2 py-0.5 rounded-full bg-emerald-50 text-emerald-700 border border-emerald-200/80">
                  ● Synced · 1.4 MB
                </span>
                <span
                  data-testid="simu-desktop-beat-badge"
                  className="px-2.5 py-0.5 rounded-full bg-[#FFF6EB] text-[#FF9100] font-bold"
                >
                  {activeBeat.badge}
                </span>
              </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-12 min-h-[430px]">
              {/* Left Command Rail */}
              <aside className="hidden md:flex md:col-span-3 flex-col justify-between bg-[#F8FAFD] border-r border-slate-200/70 p-3.5">
                <div>
                  <div className="flex items-center gap-2 px-1.5 pb-3 border-b border-slate-200/70">
                    <FundileCapMark className="h-6 w-6 shrink-0" />
                    <span
                      style={{ fontFamily: 'Afacad, sans-serif' }}
                      className="font-bold text-lg text-[#13519C] leading-none"
                    >
                      fundile
                    </span>
                    <span className="ml-auto text-[10px] font-bold px-1.5 py-0.5 rounded bg-[#F4F8FD] text-[#13519C]">
                      Gr 10
                    </span>
                  </div>

                  <div className="mt-3 grid grid-cols-2 gap-1 p-0.5 rounded-lg bg-slate-200/60 text-[10px] font-bold">
                    <div className="text-center py-1 rounded-md bg-white text-[#13519C] shadow-2xs">Self-Paced</div>
                    <div className="text-center py-1 rounded-md text-slate-500">Classwork</div>
                  </div>

                  <div className="mt-4 space-y-1.5 text-xs font-semibold">
                    <div className="text-[10px] font-bold uppercase tracking-wider text-slate-400 px-1.5 mb-1">
                      My Subjects
                    </div>
                    {[
                      { id: 'maths', name: 'Mathematics', dot: 'bg-[#93C5FD]', pct: subject === 'maths' ? `${activeBeat.mastery}%` : '72%' },
                      { id: 'accounting', name: 'Accounting', dot: 'bg-[#047857]', pct: subject === 'accounting' ? `${activeBeat.mastery}%` : '84%' },
                      { id: 'sciences', name: 'Physical Sci', dot: 'bg-[#0E7490]', pct: subject === 'sciences' ? `${activeBeat.mastery}%` : '76%' },
                    ].map((s) => (
                      <button
                        key={s.id}
                        type="button"
                        onClick={() => handleSelectSubject(s.id)}
                        className={`w-full flex items-center justify-between px-2.5 py-2 rounded-xl transition cursor-pointer ${
                          subject === s.id ? 'bg-[#13519C] text-white' : 'text-slate-600 hover:bg-white'
                        }`}
                      >
                        <span className="flex items-center gap-2">
                          <span className={`w-2 h-2 rounded-full ${s.dot}`} />
                          {s.name}
                        </span>
                        <span className={`font-mono text-[11px] ${subject === s.id ? 'opacity-90' : 'text-slate-400'}`}>
                          {s.pct}
                        </span>
                      </button>
                    ))}
                    <div className="flex items-center justify-between px-2.5 py-2 rounded-xl text-slate-400">
                      <span className="flex items-center gap-2">
                        <span className="w-2 h-2 rounded-full bg-[#4D7C0F]" />
                        Life Sciences
                      </span>
                      <span className="font-mono text-[11px]">81%</span>
                    </div>
                  </div>
                </div>

                {/* South African Learner Persona Footer */}
                <div className="pt-3 border-t border-slate-200/70 flex items-center gap-2.5 px-1">
                  <div className="w-7 h-7 rounded-full bg-[#13519C] text-white text-xs font-bold flex items-center justify-center">
                    PM
                  </div>
                  <div className="leading-tight">
                    <div className="text-xs font-bold text-[#0B2E5A]">Phindile Mncube</div>
                    <div className="text-[10px] text-slate-400">Personal LMS · Active</div>
                  </div>
                </div>
              </aside>

              {/* Main UniversalWorkspace Canvas (Zero Circular BKT Dial) */}
              <div className="md:col-span-9 p-4 sm:p-6 flex flex-col justify-between gap-3.5 bg-[#FAFBFD]">
                <div className="flex flex-wrap items-center justify-between gap-2 pb-3 border-b border-slate-200/80 bg-white rounded-xl px-3.5 py-2.5 border shadow-2xs">
                  <div className="min-w-0">
                    <div className="flex items-center gap-2 flex-wrap">
                      <span className="text-[11px] font-bold uppercase tracking-wider text-[#13519C]">{scene.eyebrow}</span>
                      <span data-testid="simu-inline-mastery" className="font-mono text-[11px] font-semibold text-slate-500">
                        • {scene.marks} Marks • {activeBeat.mastery}% Mastery
                      </span>
                    </div>
                    <div style={{ fontFamily: 'Afacad, sans-serif' }} className="text-lg sm:text-xl font-bold text-[#0B2E5A] leading-tight">
                      {scene.heading}
                    </div>
                  </div>

                  <div className="flex flex-wrap items-center gap-1 text-[10px] sm:text-[11px] font-bold">
                    <span className="px-2 py-1 rounded-lg bg-emerald-50 text-emerald-700 border border-emerald-200/70">0. Diagnostic ✓</span>
                    <span className="px-2 py-1 rounded-lg bg-emerald-50 text-emerald-700 border border-emerald-200/70">1. Scaffold ✓</span>
                    <span className="px-2 py-1 rounded-lg bg-[#13519C] text-white">2. Practice ●</span>
                    <span className={activeBeat.examReady ? 'px-2 py-1 rounded-lg bg-[#FFF6EB] text-[#FF9100] border border-[#FF9100]/30' : 'px-2 py-1 rounded-lg bg-slate-100 text-slate-400'}>
                      {activeBeat.examReady ? '3. Exam Unlocked' : '3. Exam'}
                    </span>
                    <span className="hidden sm:inline-flex items-center gap-1 ml-1 px-2 py-1 rounded-lg border border-slate-200 bg-slate-50 text-slate-600">💡 Hints</span>
                  </div>
                </div>

                <div data-testid="simu-desktop-canvas" className="space-y-3 flex-1">
                  {activeBeat.desktop}
                </div>
              </div>
            </div>
          </div>
        )}

        {deviceMode !== 'desktop' && (
          <div
            data-testid="simu-mobile-shell"
            className={`${
              deviceMode === 'both'
                ? 'lg:col-span-3 mx-auto w-full max-w-[300px] lg:max-w-none'
                : 'lg:col-span-12 mx-auto w-full max-w-[340px]'
            } transition-all duration-300`}
          >
            <div className="rounded-[34px] border-[6px] border-[#0B2E5A] bg-white shadow-[0_28px_70px_-24px_rgba(11,46,90,0.32)] overflow-hidden flex flex-col h-full min-h-[470px]">
              <div className="px-5 pt-2.5 pb-2 bg-white flex items-center justify-between text-[10px] font-bold text-slate-700">
                <span>18:04</span>
                <span className="w-16 h-3.5 rounded-full bg-[#0B2E5A]" />
                <span className="text-emerald-600">Offline Ready</span>
              </div>

              <div className="px-4 py-2 border-b border-slate-100 flex items-center justify-between bg-white">
                <div className="flex items-center gap-1.5">
                  <FundileCapMark className="h-5 w-5" />
                  <span style={{ fontFamily: 'Afacad, sans-serif' }} className="font-bold text-base text-[#13519C]">Question Desk</span>
                </div>
                <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-[#F4F8FD] text-[#13519C]">{scene.mobileChip}</span>
              </div>

              <div className="p-3.5 flex-1 flex flex-col justify-between gap-2.5 bg-[#FAFBFD]">
                {activeBeat.mobile}
              </div>

              <div className="px-3 py-2 bg-white border-t border-slate-100 grid grid-cols-4 gap-1 text-center text-[9px] font-bold text-slate-400">
                <div className="text-[#13519C] flex flex-col items-center gap-0.5"><span className="w-1.5 h-1.5 rounded-full bg-[#FF9100]" /><span>Desk</span></div>
                <div className="flex flex-col items-center gap-0.5"><span className="w-1.5 h-1.5 rounded-full bg-transparent" /><span>Practice</span></div>
                <div className="flex flex-col items-center gap-0.5"><span className="w-1.5 h-1.5 rounded-full bg-transparent" /><span>Progress</span></div>
                <div className="flex flex-col items-center gap-0.5"><span className="w-1.5 h-1.5 rounded-full bg-transparent" /><span>Profile</span></div>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* 5-Beat Interactive Scrubber */}
      <div className="mt-5 max-w-5xl mx-auto grid grid-cols-2 sm:grid-cols-5 gap-2.5">
        {BEAT_PILLS.map((pill, idx) => {
          const isCompleted = idx < beatIdx;
          const isCurrent = idx === beatIdx;
          return (
            <button
              key={pill.label}
              type="button"
              data-testid={`simu-beat-pill-${idx}`}
              onClick={() => setBeatIdx(idx)}
              className={`${idx === 4 ? 'col-span-2 sm:col-span-1 ' : ''}group text-left px-3 py-2 rounded-xl transition cursor-pointer relative overflow-hidden ${
                isCurrent ? 'bg-[#F4F8FD] border border-[#13519C]/30' : 'bg-white border border-slate-200/80 hover:border-[#13519C]/30'
              }`}
            >
              <div className={`text-[11px] font-bold ${isCurrent ? 'text-[#0B2E5A]' : 'text-slate-600'}`}>{pill.label}</div>
              <div className="mt-1.5 h-1 w-full rounded-full bg-slate-200/80 overflow-hidden">
                <div
                  key={`${subject}-${idx}-${isCurrent ? 'active' : isCompleted ? 'done' : 'idle'}-${isPlaying}`}
                  className={`h-full ${pill.barColor} rounded-full ${isCurrent && isPlaying ? 'beat-progress-active' : ''}`}
                  style={{
                    width: isCompleted ? '100%' : isCurrent && !isPlaying ? '100%' : '0%',
                    '--beat-duration': `${BEAT_DURATIONS[idx]}ms`,
                  }}
                />
              </div>
            </button>
          );
        })}
      </div>
    </div>
  );
}

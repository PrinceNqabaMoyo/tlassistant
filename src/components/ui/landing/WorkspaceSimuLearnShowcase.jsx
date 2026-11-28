import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { PanelLeftClose, PanelLeftOpen, Play, Pause } from 'lucide-react';
import { HOW_IT_WORKS } from '../../../app/constants/landingCopy';
import { SIMULEARN_SCENES } from './simuLearnScenesData';

const SUBJECT_ORDER = ['maths', 'accounting', 'sciences'];
const BEAT_DURATIONS = [2600, 2700, 3200, 4600];

const SCENE_TRANSITION = {
  enter: {
    opacity: 0,
    y: 18,
    scale: 0.96,
  },
  center: {
    opacity: 1,
    y: 0,
    scale: 1,
    transition: {
      duration: 0.46,
      ease: [0.22, 1, 0.36, 1],
    },
  },
  exit: {
    opacity: 0,
    y: -14,
    scale: 0.97,
    transition: {
      duration: 0.3,
      ease: [0.4, 0, 1, 1],
    },
  },
};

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
  const [deviceMode, setDeviceMode] = useState('desktop'); // 'desktop' | 'mobile'
  const [isRailCollapsed, setIsRailCollapsed] = useState(false);
  const [manualRailOverride, setManualRailOverride] = useState(false);

  const scene = SIMULEARN_SCENES[subject];
  const beatCount = scene.beats.length;
  const activeBeat = scene.beats[Math.min(beatIdx, beatCount - 1)];
  const hasSpatialCompanion = Boolean(activeBeat?.companion) && deviceMode === 'desktop';

  // Auto-collapse the Command Rail ~0.8s after scene fade-in completes (mirrors DesktopCommandRail.jsx)
  useEffect(() => {
    setManualRailOverride(false);
    setIsRailCollapsed(false);
    const collapseTimer = setTimeout(() => {
      setIsRailCollapsed(true);
    }, 1120);
    return () => clearTimeout(collapseTimer);
  }, [subject]);

  // If beat advances beyond beat 0 and user hasn't manually opened the rail, ensure it stays tucked away
  useEffect(() => {
    if (beatIdx > 0 && !manualRailOverride) {
      setIsRailCollapsed(true);
    }
  }, [beatIdx, manualRailOverride]);

  // Choreographed beat + scene progression
  useEffect(() => {
    if (!isPlaying) return undefined;
    const duration = BEAT_DURATIONS[beatIdx] || 3400;
    const timer = setTimeout(() => {
      if (beatIdx < beatCount - 1) {
        setBeatIdx((b) => b + 1);
      } else {
        setBeatIdx(0);
        setSubject((curr) => {
          const nextIdx = (SUBJECT_ORDER.indexOf(curr) + 1) % SUBJECT_ORDER.length;
          return SUBJECT_ORDER[nextIdx];
        });
      }
    }, duration);
    return () => clearTimeout(timer);
  }, [isPlaying, beatIdx, beatCount, subject]);

  const handleSelectSubject = (targetSubj) => {
    if (targetSubj === subject) {
      setBeatIdx(0);
      return;
    }
    setSubject(targetSubj);
    setBeatIdx(0);
  };

  const handleToggleRail = () => {
    setManualRailOverride(true);
    setIsRailCollapsed((prev) => !prev);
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

      {/* Antigravity-Inspired Rounded Dark Cinema Stage */}
      <div
        data-testid="simu-cinema-stage"
        className="mt-9 relative rounded-[32px] bg-[#060B16] border border-slate-800/90 shadow-[0_40px_100px_-32px_rgba(6,11,22,0.58)] overflow-hidden px-3 sm:px-7 lg:px-10 pt-5 pb-16 sm:pt-7 sm:pb-18 min-h-[600px] flex flex-col justify-between"
      >
        {/* Subtle Dot-Matrix Depth Field */}
        <div
          aria-hidden="true"
          className="pointer-events-none absolute inset-0 opacity-35"
          style={{
            backgroundImage: 'radial-gradient(rgba(148, 163, 184, 0.28) 1px, transparent 1px)',
            backgroundSize: '22px 22px',
            maskImage: 'radial-gradient(ellipse 80% 72% at 50% 50%, #000 35%, transparent 100%)',
            WebkitMaskImage: 'radial-gradient(ellipse 80% 72% at 50% 50%, #000 35%, transparent 100%)',
          }}
        />

        {/* Tight Antigravity-Style Luminous Edge Halo Hugging Active Product Window */}
        <div
          aria-hidden="true"
          className={`pointer-events-none absolute inset-x-8 sm:inset-x-16 top-16 bottom-16 rounded-[36px] transition-all duration-700 ${
            activeBeat.haloActive ? 'opacity-100 scale-100' : 'opacity-55 scale-95'
          }`}
          style={{
            background: hasSpatialCompanion
              ? 'radial-gradient(46% 58% at 32% 50%, rgba(29, 104, 196, 0.62) 0%, rgba(56, 189, 248, 0.24) 44%, transparent 74%), radial-gradient(44% 58% at 74% 50%, rgba(255, 145, 0, 0.56) 0%, rgba(29, 104, 196, 0.26) 48%, transparent 76%)'
              : 'radial-gradient(50% 62% at 50% 50%, rgba(29, 104, 196, 0.58) 0%, rgba(56, 189, 248, 0.22) 38%, rgba(255, 145, 0, 0.36) 62%, transparent 78%)',
            filter: 'blur(30px)',
          }}
        />

        {/* Minimal Stage Top Whisper Row: Unnumbered Subject Dots + Compact Device Pill */}
        <div className="relative z-20 flex flex-wrap items-center justify-between gap-2">
          <div className="inline-flex items-center gap-1 p-1 rounded-full bg-white/[0.06] border border-white/10 backdrop-blur-md">
            {[
              { id: 'maths', dot: 'bg-[#60A5FA]' },
              { id: 'accounting', dot: 'bg-[#34D399]' },
              { id: 'sciences', dot: 'bg-[#FF9100]' },
            ].map((item) => {
              const sc = SIMULEARN_SCENES[item.id];
              const active = subject === item.id;
              return (
                <button
                  key={item.id}
                  type="button"
                  data-testid={`simu-subj-${item.id}`}
                  onClick={() => handleSelectSubject(item.id)}
                  className={`inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full text-xs font-semibold transition cursor-pointer ${
                    active
                      ? 'bg-white text-[#0B2E5A] shadow-sm'
                      : 'text-slate-300/85 hover:text-white hover:bg-white/[0.06]'
                  }`}
                >
                  <span className={`w-2 h-2 rounded-full ${item.dot}`} />
                  <span>{sc.tabLabel}</span>
                </button>
              );
            })}
          </div>

          <div className="inline-flex items-center p-1 rounded-full bg-white/[0.06] border border-white/10 backdrop-blur-md text-xs font-semibold">
            {[
              { id: 'desktop', label: 'Desktop' },
              { id: 'mobile', label: 'Mobile' },
            ].map((mode) => (
              <button
                key={mode.id}
                type="button"
                data-testid={`simu-dev-${mode.id}`}
                onClick={() => setDeviceMode(mode.id)}
                className={`px-3 py-1 rounded-full transition cursor-pointer ${
                  deviceMode === mode.id
                    ? 'bg-white text-[#0B2E5A] shadow-xs'
                    : 'text-slate-300/80 hover:text-white'
                }`}
              >
                {mode.label}
              </button>
            ))}
          </div>
        </div>

        {/* Center Spatial Stage: Seamless Scene Transitions + Spatial Camera Pull-Back */}
        <div className="relative z-10 my-auto py-5 flex items-center justify-center">
          <AnimatePresence mode="wait">
            <motion.div
              key={`${subject}-${deviceMode}`}
              variants={SCENE_TRANSITION}
              initial="enter"
              animate="center"
              exit="exit"
              data-testid="simu-active-subject-screen"
              data-subject-screen={subject}
              className={`w-full transition-all duration-500 ease-[cubic-bezier(0.22,1,0.36,1)] ${
                hasSpatialCompanion ? 'max-w-[1060px]' : 'max-w-[820px]'
              }`}
            >
              {deviceMode === 'desktop' ? (
                <div
                  className={`grid grid-cols-1 items-stretch transition-all duration-500 ${
                    hasSpatialCompanion ? 'lg:grid-cols-12 gap-4 xl:gap-5' : ''
                  }`}
                >
                  {/* Primary Product Window: Collapsible Command Rail + Clean Workspace */}
                  <motion.div
                    layout
                    transition={{ type: 'spring', stiffness: 250, damping: 30 }}
                    data-testid="simu-desktop-shell"
                    className={`${
                      hasSpatialCompanion ? 'lg:col-span-7' : ''
                    } rounded-[24px] border border-white/80 bg-white shadow-[0_28px_80px_-20px_rgba(0,0,0,0.62)] overflow-hidden flex min-h-[410px]`}
                  >
                    {/* Authentic Collapsible Command Rail (Collapses to w-0 like DesktopCommandRail.jsx) */}
                    <aside
                      data-testid="simu-collapsible-rail"
                      data-collapsed={isRailCollapsed ? 'true' : 'false'}
                      className={`hidden md:flex flex-col justify-between bg-gradient-to-b from-[#081326] to-[#0A1933] text-white shrink-0 transition-all duration-500 ease-[cubic-bezier(0.22,1,0.36,1)] overflow-hidden select-none ${
                        isRailCollapsed && !hasSpatialCompanion
                          ? 'w-0 opacity-0 pointer-events-none border-r-0'
                          : hasSpatialCompanion
                          ? 'w-0 opacity-0 pointer-events-none border-r-0'
                          : 'w-52 opacity-100 border-r border-slate-800'
                      }`}
                    >
                      <div className="w-52 p-3.5 flex flex-col h-full justify-between">
                        <div>
                          <div className="flex items-center justify-between pb-3 border-b border-slate-800/90">
                            <div className="flex items-center gap-2 min-w-0">
                              <FundileCapMark className="h-5 w-5 shrink-0" />
                              <span className="font-bold text-xs text-white truncate">Phindile Mncube</span>
                            </div>
                            <button
                              type="button"
                              onClick={handleToggleRail}
                              className="p-1 rounded-md text-slate-400 hover:text-white hover:bg-slate-800 transition cursor-pointer"
                              title="Collapse Sidebar"
                            >
                              <PanelLeftClose className="w-3.5 h-3.5" />
                            </button>
                          </div>

                          <div className="mt-3 grid grid-cols-2 gap-1 p-0.5 rounded-lg bg-slate-800/90 text-[10px] font-bold">
                            <div className="text-center py-1 rounded-md bg-[#13519C] text-white">Self-Paced</div>
                            <div className="text-center py-1 rounded-md text-slate-400">Classwork</div>
                          </div>

                          <div className="mt-4 space-y-1 text-xs font-semibold">
                            <div className="text-[10px] font-bold uppercase tracking-wider text-slate-400 px-1.5 mb-1">
                              My Subjects
                            </div>
                            {[
                              { id: 'maths', name: 'Mathematics', dot: 'bg-[#60A5FA]' },
                              { id: 'accounting', name: 'Accounting', dot: 'bg-[#34D399]' },
                              { id: 'sciences', name: 'Physical Sci', dot: 'bg-[#FF9100]' },
                            ].map((s) => (
                              <button
                                key={s.id}
                                type="button"
                                onClick={() => handleSelectSubject(s.id)}
                                className={`w-full flex items-center gap-2 px-2.5 py-1.5 rounded-lg transition cursor-pointer text-left ${
                                  subject === s.id
                                    ? 'bg-white/12 text-white'
                                    : 'text-slate-400 hover:text-white hover:bg-white/[0.06]'
                                }`}
                              >
                                <span className={`w-2 h-2 rounded-full ${s.dot}`} />
                                <span className="truncate">{s.name}</span>
                              </button>
                            ))}
                          </div>
                        </div>

                        <div className="pt-2.5 border-t border-slate-800/90 flex items-center justify-between text-[10px] text-slate-400">
                          <span>Personal LMS</span>
                          <span className="text-emerald-400 font-semibold">● Offline Ready</span>
                        </div>
                      </div>
                    </aside>

                    {/* Clean Full-Width Question & Answer Workspace */}
                    <div className="flex-1 p-4 sm:p-5 flex flex-col gap-3 bg-white min-w-0">
                      <div className="flex flex-wrap items-center justify-between gap-2 pb-2.5 border-b border-slate-100">
                        <div className="flex items-center gap-2.5 min-w-0">
                          {(isRailCollapsed || hasSpatialCompanion) && !hasSpatialCompanion && (
                            <button
                              type="button"
                              data-testid="simu-rail-expand-btn"
                              onClick={handleToggleRail}
                              className="hidden md:inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-[#081326] text-white text-[11px] font-bold hover:bg-[#13519C] transition cursor-pointer shrink-0"
                              title="Toggle Sidebar"
                            >
                              <PanelLeftOpen className="w-3.5 h-3.5 text-[#FF9100]" />
                              <span>Sidebar</span>
                            </button>
                          )}
                          <div className="min-w-0">
                            <div className="flex items-center gap-2 flex-wrap">
                              <span className="text-[11px] font-bold uppercase tracking-wider text-[#13519C]">
                                {scene.eyebrow}
                              </span>
                              <span
                                data-testid="simu-inline-mastery"
                                className="font-mono text-[11px] font-semibold text-slate-400"
                              >
                                · {activeBeat.mastery}% Mastery
                              </span>
                            </div>
                            <div
                              style={{ fontFamily: 'Afacad, sans-serif' }}
                              className="text-lg sm:text-xl font-bold text-[#0B2E5A] leading-tight truncate"
                            >
                              {scene.heading}
                            </div>
                          </div>
                        </div>

                        <div className="flex items-center gap-1.5">
                          {activeBeat.examReady && (
                            <span className="px-2.5 py-0.5 rounded-full bg-emerald-50 text-emerald-700 border border-emerald-200 text-[10px] font-bold">
                              Exam Unlocked
                            </span>
                          )}
                          <span
                            data-testid="simu-desktop-beat-badge"
                            className="px-2.5 py-0.5 rounded-full bg-[#FFF6EB] text-[#FF9100] border border-[#FF9100]/25 text-[11px] font-bold"
                          >
                            {activeBeat.badge}
                          </span>
                        </div>
                      </div>

                      <div data-testid="simu-desktop-canvas" className="space-y-3 flex-1 flex flex-col justify-center">
                        {activeBeat.desktop}
                      </div>
                    </div>
                  </motion.div>

                  {/* Spatial Pull-Back Companion Window (Appears Side-by-Side on Beat 4 like Antigravity 00:05–00:09) */}
                  <AnimatePresence>
                    {hasSpatialCompanion && (
                      <motion.div
                        key={`${subject}-companion`}
                        initial={{ opacity: 0, x: 34, scale: 0.95 }}
                        animate={{ opacity: 1, x: 0, scale: 1 }}
                        exit={{ opacity: 0, x: 24, scale: 0.96 }}
                        transition={{ duration: 0.42, ease: [0.22, 1, 0.36, 1] }}
                        data-testid="simu-spatial-companion"
                        className="lg:col-span-5 rounded-[24px] border border-white/90 bg-white p-4 sm:p-5 shadow-[0_28px_80px_-20px_rgba(0,0,0,0.65),0_0_40px_-10px_rgba(255,145,0,0.28)] flex flex-col justify-between"
                      >
                        {activeBeat.companion}
                      </motion.div>
                    )}
                  </AnimatePresence>
                </div>
              ) : (
                <div data-testid="simu-mobile-shell" className="mx-auto w-full max-w-[350px]">
                  <div className="rounded-[34px] border-[5px] border-slate-700/90 bg-white shadow-[0_28px_80px_-18px_rgba(0,0,0,0.7)] overflow-hidden flex flex-col min-h-[450px]">
                    <div className="px-5 pt-2.5 pb-2 bg-white flex items-center justify-between text-[10px] font-bold text-slate-700">
                      <span>18:04</span>
                      <span className="w-16 h-3.5 rounded-full bg-[#060B16]" />
                      <span className="text-emerald-600">Offline</span>
                    </div>

                    <div className="px-4 py-2 border-b border-slate-100 flex items-center justify-between bg-white">
                      <div className="flex items-center gap-1.5">
                        <FundileCapMark className="h-5 w-5" />
                        <span style={{ fontFamily: 'Afacad, sans-serif' }} className="font-bold text-base text-[#13519C]">
                          {scene.mobileChip}
                        </span>
                      </div>
                      <span className="px-2 py-0.5 rounded-full text-[9px] font-bold bg-[#FFF6EB] text-[#FF9100]">
                        {activeBeat.badge}
                      </span>
                    </div>

                    <div className="p-3.5 flex-1 flex flex-col justify-start gap-2.5 bg-[#FAFBFD]">
                      {activeBeat.mobile}
                    </div>

                    <div className="px-3 py-2 bg-white border-t border-slate-100 grid grid-cols-4 gap-1 text-center text-[9px] font-bold text-slate-400">
                      <div className="text-[#13519C] flex flex-col items-center gap-0.5">
                        <span className="w-1.5 h-1.5 rounded-full bg-[#FF9100]" />
                        <span>Desk</span>
                      </div>
                      <div className="flex flex-col items-center gap-0.5">
                        <span className="w-1.5 h-1.5 rounded-full bg-transparent" />
                        <span>Practice</span>
                      </div>
                      <div className="flex flex-col items-center gap-0.5">
                        <span className="w-1.5 h-1.5 rounded-full bg-transparent" />
                        <span>Progress</span>
                      </div>
                      <div className="flex flex-col items-center gap-0.5">
                        <span className="w-1.5 h-1.5 rounded-full bg-transparent" />
                        <span>Profile</span>
                      </div>
                    </div>
                  </div>
                </div>
              )}
            </motion.div>
          </AnimatePresence>
        </div>

        {/* Bottom Antigravity Floating Glass Context Pill + Minimal Corner Play/Pause */}
        <div className="absolute inset-x-0 bottom-4 px-5 sm:px-8 z-20 flex items-center justify-center pointer-events-none">
          <AnimatePresence mode="wait">
            <motion.div
              key={`${subject}-pill`}
              initial={{ opacity: 0, y: 6 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -6 }}
              transition={{ duration: 0.24 }}
              data-testid="simu-floating-context-pill"
              className="pointer-events-auto inline-flex items-center gap-2.5 px-4 py-1.5 rounded-full bg-white/10 border border-white/18 backdrop-blur-md text-xs font-semibold text-white shadow-lg"
            >
              <span>{scene.floatingPill}</span>
              <span className="flex items-center gap-1 ml-1">
                {scene.beats.map((_, idx) => (
                  <button
                    key={idx}
                    type="button"
                    data-testid={`simu-beat-pill-${idx}`}
                    onClick={() => setBeatIdx(idx)}
                    aria-label={`Jump to moment ${idx + 1}`}
                    className={`h-1.5 rounded-full transition-all duration-300 cursor-pointer ${
                      idx === beatIdx ? 'w-5 bg-[#FF9100]' : 'w-1.5 bg-white/35 hover:bg-white/65'
                    }`}
                  />
                ))}
              </span>
            </motion.div>
          </AnimatePresence>

          <button
            type="button"
            data-testid="simu-play-toggle"
            onClick={() => setIsPlaying((p) => !p)}
            aria-label={isPlaying ? 'Pause walkthrough' : 'Play walkthrough'}
            className="pointer-events-auto absolute right-5 sm:right-8 inline-flex items-center justify-center w-9 h-9 rounded-full bg-white/10 hover:bg-white/20 border border-white/18 text-white backdrop-blur-md transition cursor-pointer"
          >
            {isPlaying ? <Pause className="w-3.5 h-3.5" /> : <Play className="w-3.5 h-3.5 translate-x-0.5" />}
          </button>
        </div>
      </div>
    </div>
  );
}

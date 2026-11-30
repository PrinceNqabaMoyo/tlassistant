import React, { useState, useEffect } from 'react';
import HumanHeartSvg from '../modalities/diagram_bank/HumanHeartSvg';
import { HeartPulse, Info, Play, Pause } from 'lucide-react';

/**
 * Pedagogical Reference Landmarks for the Exploratory Visual Aid Sidecar.
 * Strictly highlights physiological circuits and directional oxygenation pathways
 * without leaking the specific chamber/valve target names tested by Pin A / Pin B.
 */
const ATLAS_LANDMARKS = [
  { text: 'Systemic Outflow (To Body)', anchor: [300, 95], default_box: [540, 65], side: 'right', role: 'landmark' },
  { text: 'Venous Inflow (From Body)', anchor: [210, 120], default_box: [60, 75], side: 'left', role: 'landmark' },
  { text: 'Pulmonary Outflow (To Lungs)', anchor: [350, 145], default_box: [540, 120], side: 'right', role: 'landmark' },
  { text: 'Deoxygenated Side (Right)', anchor: [215, 235], default_box: [60, 200], side: 'left', role: 'landmark' },
  { text: 'Oxygenated Side (Left)', anchor: [375, 215], default_box: [540, 215], side: 'right', role: 'landmark' },
  { text: 'Thin Wall (Low Pressure)', anchor: [270, 355], default_box: [60, 365], side: 'left', role: 'landmark' },
  { text: 'Thick Myocardium (High Pressure)', anchor: [380, 340], default_box: [540, 360], side: 'right', role: 'landmark' },
  { text: 'Septum (Prevents Mixing)', anchor: [325, 350], default_box: [540, 415], side: 'right', role: 'landmark' },
];

const CYCLE_STATES = [
  {
    id: 'static',
    label: 'Anatomical Overview',
    duration: 'Resting Reference',
    ecgWave: 'Resting Baseline',
    desc: 'Compare how the 3D coronal cross-section translates into a directional blood-flow schematic and a 2D examination line-art drawing.',
  },
  {
    id: 'atrial_systole',
    label: '1. Atrial Systole',
    duration: '0,1 s',
    ecgWave: 'P-Wave (SA Node Depolarisation)',
    desc: 'Both upper receiving chambers contract simultaneously for 0,1 s, forcing blood downward through the open atrioventricular valves into the lower pumping chambers.',
  },
  {
    id: 'ventricular_systole',
    label: '2. Ventricular Systole ("Lubb")',
    duration: '0,3 s',
    ecgWave: 'QRS Complex (AV/Purkinje Contraction)',
    desc: 'The muscular lower chambers contract forcefully from the apex upward. High pressure snaps the atrioventricular valves shut ("lubb" sound) and ejects blood into the outgoing arteries.',
  },
  {
    id: 'general_diastole',
    label: '3. General Diastole ("Dubb")',
    duration: '0,4 s',
    ecgWave: 'T-Wave & Isoelectric Recovery',
    desc: 'All four chambers relax for 0,4 s. Arterial back-pressure snaps the semilunar valves shut ("dubb" sound) while blood flows passively into the upper chambers.',
  },
];

const LIVE_SEQUENCE = ['atrial_systole', 'ventricular_systole', 'general_diastole'];

export default function CardiovascularAtlasAid() {
  const [cycleState, setCycleState] = useState('static');
  const [isPlaying, setIsPlaying] = useState(false);
  const activeMeta = CYCLE_STATES.find((c) => c.id === cycleState) || CYCLE_STATES[0];

  useEffect(() => {
    if (!isPlaying) return undefined;
    const stepMs =
      cycleState === 'atrial_systole' ? 1100 :
      cycleState === 'ventricular_systole' ? 1600 : 1800;
    const timer = setTimeout(() => {
      const idx = LIVE_SEQUENCE.indexOf(cycleState);
      const nextState = LIVE_SEQUENCE[(idx + 1) % LIVE_SEQUENCE.length];
      setCycleState(nextState);
    }, stepMs);
    return () => clearTimeout(timer);
  }, [isPlaying, cycleState]);

  const handleTogglePlay = () => {
    if (!isPlaying) {
      if (cycleState === 'static') setCycleState('atrial_systole');
      setIsPlaying(true);
    } else {
      setIsPlaying(false);
    }
  };

  return (
    <div data-testid="cardiovascular-atlas-aid" className="space-y-4">
      <div className="p-3 bg-white border border-slate-200 rounded-xl space-y-2.5">
        <div className="flex items-center justify-between gap-2">
          <span className="text-xs font-bold text-slate-800 flex items-center gap-1.5">
            <HeartPulse className="w-4 h-4 text-rose-600" />
            <span>Live 0,8 s Cardiac Cycle &amp; ECG Explorer</span>
          </span>
          <div className="flex items-center gap-1.5">
            <button
              type="button"
              data-testid="btn-play-cardiac-cycle"
              onClick={handleTogglePlay}
              className={`inline-flex items-center gap-1 px-2.5 py-1 rounded-lg text-[11px] font-bold transition cursor-pointer ${
                isPlaying
                  ? 'bg-rose-600 text-white shadow-2xs'
                  : 'bg-[#13519C] text-white hover:bg-[#0F4280] shadow-2xs'
              }`}
            >
              {isPlaying ? <Pause className="w-3 h-3" /> : <Play className="w-3 h-3 fill-white" />}
              <span>{isPlaying ? 'Pause Beat' : 'Pump Live (75 bpm)'}</span>
            </button>
            <span className="text-[11px] font-mono tabular-nums text-indigo-700 bg-indigo-50 px-2 py-0.5 rounded border border-indigo-200">
              {activeMeta.duration}
            </span>
          </div>
        </div>

        <div className="grid grid-cols-2 gap-1.5">
          {CYCLE_STATES.map((st) => (
            <button
              key={st.id}
              type="button"
              data-testid={`btn-atlas-phase-${st.id}`}
              onClick={() => {
                setIsPlaying(false);
                setCycleState(st.id);
              }}
              className={`px-2.5 py-1.5 rounded-lg text-left text-[11px] font-semibold transition border cursor-pointer ${
                cycleState === st.id
                  ? 'bg-[#13519C] text-white border-[#13519C] shadow-2xs'
                  : 'bg-slate-50 text-slate-700 border-slate-200 hover:bg-slate-100'
              }`}
            >
              {st.label}
            </button>
          ))}
        </div>

        {/* Synchronized P-QRS-T Electrocardiogram Strip */}
        <div
          data-testid="heart-ecg-strip"
          className="px-3 py-2 rounded-lg bg-slate-900 border border-slate-800 flex items-center justify-between gap-3"
        >
          <svg viewBox="0 0 260 54" className="w-44 h-10 shrink-0">
            <line x1="0" y1="36" x2="260" y2="36" stroke="#334155" strokeWidth="1" strokeDasharray="3 3" />
            {/* P-wave */}
            <path
              d="M 8 36 L 34 36 Q 48 18 62 36 L 82 36"
              fill="none"
              stroke={cycleState === 'atrial_systole' ? '#38BDF8' : '#64748B'}
              strokeWidth={cycleState === 'atrial_systole' ? '3' : '1.8'}
            />
            {/* QRS complex */}
            <path
              d="M 82 36 L 94 36 L 102 44 L 114 6 L 126 48 L 135 36 L 158 36"
              fill="none"
              stroke={cycleState === 'ventricular_systole' ? '#FB7185' : '#64748B'}
              strokeWidth={cycleState === 'ventricular_systole' ? '3' : '1.8'}
            />
            {/* T-wave & Diastole */}
            <path
              d="M 158 36 Q 178 16 198 36 L 252 36"
              fill="none"
              stroke={cycleState === 'general_diastole' ? '#34D399' : '#64748B'}
              strokeWidth={cycleState === 'general_diastole' ? '3' : '1.8'}
            />
            <text x="48" y="14" textAnchor="middle" fontSize="9" fontFamily="monospace" fill="#94A3B8">P</text>
            <text x="114" y="14" textAnchor="middle" fontSize="9" fontFamily="monospace" fill="#FDA4AF">QRS</text>
            <text x="178" y="14" textAnchor="middle" fontSize="9" fontFamily="monospace" fill="#6EE7B7">T</text>
          </svg>
          <div className="text-right min-w-0">
            <div className="text-[10px] font-mono uppercase tracking-wider text-slate-400">ECG Trace</div>
            <div className="text-[11px] font-bold text-emerald-300 truncate">{activeMeta.ecgWave}</div>
          </div>
        </div>

        <div className="p-2.5 bg-slate-50 border border-slate-200/80 rounded-lg text-xs text-slate-700 flex items-start gap-2">
          <Info className="w-4 h-4 text-[#13519C] shrink-0 mt-0.5" />
          <span>{activeMeta.desc}</span>
        </div>
      </div>

      <div className="p-3 bg-white border border-slate-200 rounded-xl">
        <HumanHeartSvg
          pins={[]}
          landmarks={ATLAS_LANDMARKS}
          state={cycleState}
          gradeMask="g9"
          allowViewSwitch={true}
          defaultView="textbook"
        />
      </div>
    </div>
  );
}

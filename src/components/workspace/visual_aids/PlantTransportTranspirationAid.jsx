import React, { useState, useMemo } from 'react';
import { Droplets, Sun, Wind, ArrowUpDown, Info } from 'lucide-react';

/**
 * PlantTransportTranspirationAid — Live Xylem Cohesion-Tension, Phloem Translocation & Guard Cell Stomatal Lab
 *
 * Addresses Grade 10 Life Sciences ("Support and transport systems in plants") and
 * Grade 8/9 Natural Sciences ("Photosynthesis, leaf anatomy & plant transport").
 */
export default function PlantTransportTranspirationAid() {
  const [lightPct, setLightPct] = useState(75);
  const [windKmh, setWindKmh] = useState(18);
  const [humidityPct, setHumidityPct] = useState(40);
  const [sinkDirection, setSinkDirection] = useState('down_to_roots');

  const metrics = useMemo(() => {
    // Stomatal aperture widens with light (K+ influx lowers psi_w in guard cells), narrows in extreme drought
    const poreUm = Math.max(1, Math.min(14, Math.round((lightPct / 100) * 12 + (humidityPct > 20 ? 2 : -2))));
    // Vapour pressure deficit rises as humidity drops and wind sweeps boundary layer
    const vpdFactor = (105 - humidityPct) / 65;
    const windFactor = 1 + windKmh / 35;
    const rateMmMin = Number(((poreUm / 10) * vpdFactor * windFactor * 2.4).toFixed(2));
    const animDurSec = Math.max(0.55, Number((3.2 / Math.max(0.4, rateMmMin)).toFixed(2)));
    return { poreUm, rateMmMin, animDurSec };
  }, [lightPct, windKmh, humidityPct]);

  return (
    <div data-testid="plant-transport-aid" className="space-y-4 text-slate-800">
      {/* Environmental Controls & Potometer Readout */}
      <div className="p-3.5 bg-white border border-slate-200 rounded-xl space-y-3 shadow-2xs">
        <div className="flex items-center justify-between gap-2">
          <div className="flex items-center gap-2">
            <Droplets className="w-4 h-4 text-sky-600" />
            <h4 className="text-xs font-bold text-slate-900">
              Xylem Transpiration Pull, Stomatal Guard Cells &amp; Phloem Translocation
            </h4>
          </div>
          <span
            data-testid="potometer-rate-badge"
            className="px-2.5 py-0.5 rounded-md bg-emerald-50 border border-emerald-200 text-emerald-800 font-mono tabular-nums text-[11px] font-bold"
          >
            {metrics.rateMmMin.toFixed(2).replace('.', ',')} mm/min
          </span>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 text-xs">
          <label className="p-2 rounded-lg bg-slate-50 border border-slate-200 space-y-1">
            <div className="flex items-center justify-between font-semibold text-slate-700">
              <span className="flex items-center gap-1"><Sun className="w-3.5 h-3.5 text-amber-500" /> Light</span>
              <span className="font-mono tabular-nums">{lightPct}%</span>
            </div>
            <input
              type="range"
              data-testid="slider-plant-light"
              min="0"
              max="100"
              value={lightPct}
              onChange={(e) => setLightPct(Number(e.target.value))}
              className="w-full accent-[#13519C] cursor-pointer"
            />
          </label>

          <label className="p-2 rounded-lg bg-slate-50 border border-slate-200 space-y-1">
            <div className="flex items-center justify-between font-semibold text-slate-700">
              <span className="flex items-center gap-1"><Wind className="w-3.5 h-3.5 text-teal-600" /> Wind</span>
              <span className="font-mono tabular-nums">{windKmh} km/h</span>
            </div>
            <input
              type="range"
              data-testid="slider-plant-wind"
              min="0"
              max="45"
              value={windKmh}
              onChange={(e) => setWindKmh(Number(e.target.value))}
              className="w-full accent-[#13519C] cursor-pointer"
            />
          </label>

          <label className="p-2 rounded-lg bg-slate-50 border border-slate-200 space-y-1">
            <div className="flex items-center justify-between font-semibold text-slate-700">
              <span className="flex items-center gap-1"><Droplets className="w-3.5 h-3.5 text-blue-600" /> Humidity</span>
              <span className="font-mono tabular-nums">{humidityPct}%</span>
            </div>
            <input
              type="range"
              data-testid="slider-plant-humidity"
              min="10"
              max="95"
              value={humidityPct}
              onChange={(e) => setHumidityPct(Number(e.target.value))}
              className="w-full accent-[#13519C] cursor-pointer"
            />
          </label>
        </div>

        <div className="flex items-center justify-between gap-2 pt-1">
          <span className="text-[11px] font-semibold text-slate-600 flex items-center gap-1.5">
            <ArrowUpDown className="w-3.5 h-3.5 text-amber-600" />
            Phloem Active Translocation Season:
          </span>
          <div className="flex gap-1.5">
            <button
              type="button"
              data-testid="btn-phloem-summer"
              onClick={() => setSinkDirection('down_to_roots')}
              className={`px-2.5 py-1 rounded-lg text-[11px] font-bold border transition cursor-pointer ${
                sinkDirection === 'down_to_roots'
                  ? 'bg-[#13519C] text-white border-[#13519C]'
                  : 'bg-slate-50 text-slate-700 border-slate-200 hover:bg-slate-100'
              }`}
            >
              Leaf Source → Root Sink
            </button>
            <button
              type="button"
              data-testid="btn-phloem-spring"
              onClick={() => setSinkDirection('up_to_buds')}
              className={`px-2.5 py-1 rounded-lg text-[11px] font-bold border transition cursor-pointer ${
                sinkDirection === 'up_to_buds'
                  ? 'bg-[#13519C] text-white border-[#13519C]'
                  : 'bg-slate-50 text-slate-700 border-slate-200 hover:bg-slate-100'
              }`}
            >
              Root Tuber → Growing Bud
            </button>
          </div>
        </div>
      </div>

      {/* Live Animated SVG Vascular Bundle + Guard Cell Stoma */}
      <div className="p-3 bg-white border border-slate-200 rounded-xl">
        <svg
          data-testid="plant-transport-svg"
          viewBox="0 0 560 300"
          className="w-full h-auto rounded-lg bg-[#FAF8F3] border border-slate-200"
        >
          {/* Column 1: Dead Lignified Xylem Vessel (Unidirectional Upward Cohesion-Tension) */}
          <text x="115" y="24" textAnchor="middle" fontSize="10" fontWeight="800" fill="#0F172A">
            XYLEM VESSEL (↑ H₂O)
          </text>
          <text x="115" y="38" textAnchor="middle" fontSize="9.5" fill="#475569">
            Dead lignified walls • Passive H₂O + ions
          </text>
          <rect x="78" y="48" width="74" height="218" fill="#E0F2FE" stroke="#78350F" strokeWidth="5" rx="4" />
          {/* Spiral lignin thickening rings */}
          {[75, 115, 155, 195, 235].map((ly) => (
            <path
              key={ly}
              d={`M 78 ${ly} Q 115 ${ly - 10} 152 ${ly}`}
              fill="none"
              stroke="#92400E"
              strokeWidth="2.5"
              strokeOpacity="0.55"
            />
          ))}
          {/* Rising H2O Cohesion-Tension Stream */}
          {[0, 0.25, 0.5, 0.75].map((frac, idx) => (
            <circle key={idx} cx={102 + (idx % 2) * 24} cy="250" r="6" fill="#0284C7">
              <animate
                attributeName="cy"
                values="256;56"
                dur={`${metrics.animDurSec}s`}
                begin={`${frac * metrics.animDurSec}s`}
                repeatCount="indefinite"
              />
            </circle>
          ))}
          <text x="115" y="284" textAnchor="middle" fontSize="10" fontFamily="monospace" fontWeight="700" fill="#0369A1">
            Root Hair Osmosis (High ψw) → Leaf
          </text>

          {/* Column 2: Living Phloem Sieve Tube & Companion Cell (Bidirectional Active Translocation) */}
          <text x="292" y="24" textAnchor="middle" fontSize="10" fontWeight="800" fill="#0F172A">
            PHLOEM SIEVE TUBE (↕)
          </text>
          <text x="295" y="38" textAnchor="middle" fontSize="9.5" fill="#475569">
            Living cytoplasm • Sieve plates + ATP
          </text>
          <rect x="252" y="48" width="64" height="218" fill="#FEF3C7" stroke="#15803D" strokeWidth="3" rx="4" />
          {/* Companion cell with nucleus & mitochondria */}
          <rect x="316" y="48" width="28" height="218" fill="#DCFCE7" stroke="#15803D" strokeWidth="2" />
          <ellipse cx="330" cy="145" rx="7" ry="14" fill="#166534" fillOpacity="0.65" />
          {/* Perforated sieve plates */}
          {[105, 165, 220].map((sy) => (
            <line key={sy} x1="254" y1={sy} x2="314" y2={sy} stroke="#15803D" strokeWidth="2.5" strokeDasharray="5 4" />
          ))}
          {/* Animated Sucrose Solutes */}
          <g data-testid="phloem-translocation-stream">
            {[0, 0.33, 0.66].map((frac, idx) => (
              <circle key={idx} cx={274 + (idx % 2) * 18} cy="150" r="5.5" fill="#D97706">
                <animate
                  attributeName="cy"
                  values={sinkDirection === 'down_to_roots' ? '58;254' : '254;58'}
                  dur="2.1s"
                  begin={`${frac * 2.1}s`}
                  repeatCount="indefinite"
                />
              </circle>
            ))}
          </g>
          <text x="295" y="284" textAnchor="middle" fontSize="10" fontFamily="monospace" fontWeight="700" fill="#B45309">
            {sinkDirection === 'down_to_roots' ? 'Sucrose: Leaf → Root Storage' : 'Sucrose: Root → New Buds'}
          </text>

          {/* Column 3: Guard Cell Stomatal Pore Aperture */}
          <text x="462" y="24" textAnchor="middle" fontSize="10" fontWeight="800" fill="#0F172A">
            STOMATAL PORE (K⁺)
          </text>
          <text x="462" y="38" textAnchor="middle" fontSize="9.5" fill="#475569">
            Aperture: {metrics.poreUm} µm
          </text>
          <rect x="392" y="54" width="140" height="206" rx="12" fill="#F0FDF4" stroke="#BBF7D0" strokeWidth="1.5" />
          {/* Left & Right Kidney-Shaped Guard Cells */}
          <path
            d={`M 462 86 C ${415 - metrics.poreUm} 110, ${415 - metrics.poreUm} 204, 462 228 C ${456 - metrics.poreUm} 195, ${456 - metrics.poreUm} 118, 462 86 Z`}
            fill="#4ADE80"
            stroke="#166534"
            strokeWidth="2.5"
          />
          <path
            d={`M 462 86 C ${509 + metrics.poreUm} 110, ${509 + metrics.poreUm} 204, 462 228 C ${468 + metrics.poreUm} 195, ${468 + metrics.poreUm} 118, 462 86 Z`}
            fill="#4ADE80"
            stroke="#166534"
            strokeWidth="2.5"
          />
          <ellipse
            cx="462"
            cy="157"
            rx={Math.max(1.5, metrics.poreUm * 0.9)}
            ry="44"
            fill="#0F172A"
          />
          <text x="462" y="250" textAnchor="middle" fontSize="9.5" fontFamily="monospace" fontWeight="700" fill="#166534">
            {metrics.poreUm >= 7 ? 'Turgid Guard Cells (Open)' : 'Flaccid Guard Cells (Closing)'}
          </text>
          <text x="462" y="284" textAnchor="middle" fontSize="10" fontFamily="monospace" fontWeight="700" fill="#0F766E">
            H₂O Vapour Diffuses Out
          </text>
        </svg>
      </div>

      <div className="p-2.5 bg-slate-50 border border-slate-200 rounded-lg text-xs text-slate-700 flex items-start gap-2">
        <Info className="w-4 h-4 text-[#13519C] shrink-0 mt-0.5" />
        <span>
          <strong>Cohesion-Tension Mechanism:</strong> Evaporation from spongy mesophyll cell walls lowers water potential in the leaf, pulling an unbroken column of H₂O upward through dead, hollow lignified xylem vessels without ATP, whereas living phloem sieve tubes require companion-cell ATP for bidirectional sucrose translocation.
        </span>
      </div>
    </div>
  );
}

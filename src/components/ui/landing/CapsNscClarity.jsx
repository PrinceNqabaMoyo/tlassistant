import React from 'react';
import { ArrowRight, ArrowDown } from 'lucide-react';
import { NATIONAL_CURRICULUM_ALIGNMENT } from '../../../app/constants/landingCopy';

// Dissolves the "independent schools teach a different curriculum" myth with the
// accurate South African National Curriculum foundation frame.
const CapsNscClarity = ({ isLightPalette }) => {
    const heading = isLightPalette ? 'text-slate-950' : 'text-white';
    const body = isLightPalette ? 'text-slate-600' : 'text-slate-300';
    const muted = isLightPalette ? 'text-slate-500' : 'text-white/60';
    const card = isLightPalette
        ? 'rounded-[28px] border border-sky-100 bg-white p-6 shadow-lg shadow-sky-100/35'
        : 'rounded-[28px] border border-white/10 bg-white/5 p-6 backdrop-blur-sm';
    const chip = isLightPalette
        ? 'rounded-2xl border border-sky-100 bg-slate-50 px-4 py-3 text-center'
        : 'rounded-2xl border border-white/10 bg-slate-950/60 px-4 py-3 text-center';

    const { flow, table } = NATIONAL_CURRICULUM_ALIGNMENT;

    return (
        <div className="mt-24">
            <div className="max-w-3xl">
                <p className="text-sm font-semibold uppercase tracking-[0.3em] text-[#FFD166]">{NATIONAL_CURRICULUM_ALIGNMENT.eyebrow}</p>
                <h2 className={`mt-4 text-4xl font-bold tracking-tight sm:text-5xl ${heading}`} style={{ fontFamily: 'Afacad, sans-serif' }}>
                    {NATIONAL_CURRICULUM_ALIGNMENT.title}
                </h2>
                <p className={`mt-5 text-lg leading-8 ${body}`}>{NATIONAL_CURRICULUM_ALIGNMENT.intro}</p>
            </div>

            {/* "Did you know" highlight band */}
            <div className={`mt-8 rounded-[28px] border px-6 py-5 ${isLightPalette ? 'border-[#FF9100]/30 bg-[#FF9100]/8' : 'border-[#FF9100]/35 bg-[#FF9100]/12'}`}>
                <p className={`text-lg font-semibold leading-8 ${heading}`}>{NATIONAL_CURRICULUM_ALIGNMENT.didYouKnow}</p>
            </div>

            {/* National foundation -> three school contexts -> Senior Certificate readiness */}
            <div className={`mt-10 ${card}`}>
                <div className="grid items-center gap-4 lg:grid-cols-[0.9fr_auto_1.4fr_auto_0.9fr]">
                    <div className={`${chip} h-full`}>
                        <p className={`text-lg font-bold ${heading}`}>{flow.foundation.label}</p>
                        <p className={`mt-1 text-xs leading-5 ${muted}`}>{flow.foundation.caption}</p>
                    </div>

                    <div className="flex justify-center">
                        <ArrowRight className={`hidden h-6 w-6 lg:block ${muted}`} />
                        <ArrowDown className={`h-6 w-6 lg:hidden ${muted}`} />
                    </div>

                    <div className="grid gap-3 sm:grid-cols-3">
                        {flow.bodies.map((b) => (
                            <div key={b.label} className={chip}>
                                <p className={`text-base font-bold ${heading}`}>{b.label}</p>
                                <p className={`mt-1 text-xs leading-5 ${muted}`}>{b.caption}</p>
                            </div>
                        ))}
                    </div>

                    <div className="flex justify-center">
                        <ArrowRight className={`hidden h-6 w-6 lg:block ${muted}`} />
                        <ArrowDown className={`h-6 w-6 lg:hidden ${muted}`} />
                    </div>

                    <div className={`rounded-2xl border px-4 py-3 text-center ${isLightPalette ? 'border-[#2B7BD8]/30 bg-[#13519C]/8' : 'border-[#2B7BD8]/40 bg-[#13519C]/20'} h-full`}>
                        <p className={`text-lg font-bold ${heading}`}>{flow.outcome.label}</p>
                        <p className={`mt-1 text-xs leading-5 ${muted}`}>{flow.outcome.caption}</p>
                    </div>
                </div>
            </div>

            {/* Comparison table */}
            <div className={`mt-6 overflow-hidden ${card}`}>
                <div className="overflow-x-auto">
                    <table className="w-full border-collapse text-left text-sm">
                        <thead>
                            <tr>
                                <th className={`py-3 pr-4 text-xs font-semibold uppercase tracking-[0.2em] ${muted}`}></th>
                                {table.columns.map((col) => (
                                    <th key={col} className={`py-3 px-4 text-base font-bold ${heading}`}>{col}</th>
                                ))}
                            </tr>
                        </thead>
                        <tbody>
                            {table.rows.map((row, rIdx) => (
                                <tr key={row.label} className={rIdx < table.rows.length - 1 ? (isLightPalette ? 'border-b border-sky-100' : 'border-b border-white/10') : ''}>
                                    <td className={`py-3 pr-4 align-top text-sm font-semibold ${heading}`}>{row.label}</td>
                                    {row.values.map((v, i) => (
                                        <td key={i} className={`py-3 px-4 align-top leading-6 ${body}`}>{v}</td>
                                    ))}
                                </tr>
                            ))}
                        </tbody>
                    </table>
                </div>
                <p className={`mt-3 text-xs leading-6 ${muted}`}>
                    The first three rows are identical across all three bodies — that is the point. Only assessment style differs.
                </p>
            </div>

            <div className={`mt-6 rounded-[28px] border px-6 py-5 ${isLightPalette ? 'border-[#2B7BD8]/25 bg-[#13519C]/6' : 'border-[#2B7BD8]/35 bg-[#13519C]/15'}`}>
                <p className={`text-lg font-semibold leading-8 ${heading}`}>{CAPS_NSC.framing}</p>
                <p className={`mt-3 text-xs leading-6 ${muted}`}>{CAPS_NSC.disclaimer}</p>
            </div>
        </div>
    );
};

export default CapsNscClarity;

import React, { useState, useEffect, useMemo } from 'react';
import {
  ChevronLeft,
  Calendar,
  CheckCircle2,
  RotateCcw,
  Save,
  Clock,
  AlertTriangle,
} from 'lucide-react';
import {
  DEFAULT_ACADEMIC_CALENDAR_2027,
  fetchAcademicCalendar,
  saveAcademicCalendar,
  resolveAcademicCountdown,
} from '../../services/academicCalendarService';

const TERM_ROWS = [
  {
    num: 1,
    title: 'Term 1 (Summer / Opening Term)',
    startKey: 'term1Start',
    endKey: 'term1End',
    examKey: 'term1ExamStart',
    examHelp: 'Blank = auto 14 days before Term 1 close (final 2 weeks exam window)',
  },
  {
    num: 2,
    title: 'Term 2 (June Supplemental & Mid-Year)',
    startKey: 'term2Start',
    endKey: 'term2End',
    examKey: 'term2ExamStart',
    examHelp: 'Start of June Senior Supplemental & Mid-Year exam window',
  },
  {
    num: 3,
    title: 'Term 3 (Trial & Preparatory Term)',
    startKey: 'term3Start',
    endKey: 'term3End',
    examKey: 'term3ExamStart',
    examHelp: 'Blank = auto 14 days before Term 3 close (final 2 weeks exam window)',
  },
  {
    num: 4,
    title: 'Term 4 (Grade 12 Final & Year-End Exams)',
    startKey: 'term4Start',
    endKey: 'term4End',
    examKey: 'term4ExamStart',
    examHelp: 'Start of Grade 12 Final & Year-End examination window',
  },
];

export default function SuperAdminAcademicCalendarView({ currentUser, db, onBack }) {
  const [form, setForm] = useState(() => ({ ...DEFAULT_ACADEMIC_CALENDAR_2027 }));
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [statusMsg, setStatusMsg] = useState(null);
  const [errorMsg, setErrorMsg] = useState('');
  const [previewDateIso, setPreviewDateIso] = useState(() => {
    const now = new Date();
    return now.toISOString().slice(0, 10);
  });

  const isAuthorizedOwner = Boolean(currentUser?.isOwner || currentUser?.isSuperAdmin);

  useEffect(() => {
    let active = true;
    fetchAcademicCalendar(db).then((loaded) => {
      if (active) {
        setForm(loaded);
        setLoading(false);
      }
    });
    return () => {
      active = false;
    };
  }, [db]);

  const handleField = (key, value) => {
    setForm((prev) => ({ ...prev, [key]: value }));
    setStatusMsg(null);
    setErrorMsg('');
  };

  const handleResetDefaults = () => {
    setForm({ ...DEFAULT_ACADEMIC_CALENDAR_2027 });
    setStatusMsg('Restored 2027 national term defaults in editor. Click Save & Publish to apply live.');
    setErrorMsg('');
  };

  const handleSave = async (e) => {
    e.preventDefault();
    if (!isAuthorizedOwner) {
      setErrorMsg('Super Admin / Platform Owner clearance required.');
      return;
    }
    setSaving(true);
    setErrorMsg('');
    setStatusMsg(null);
    try {
      const saved = await saveAcademicCalendar(db, form, currentUser);
      setForm(saved);
      setStatusMsg('Academic calendar saved to Firestore and live on the Landing Page countdown.');
    } catch (err) {
      setErrorMsg(err?.message || 'Failed to save calendar to Firestore.');
    } finally {
      setSaving(false);
    }
  };

  const simulatedNow = useMemo(() => {
    if (!previewDateIso) return new Date();
    const parsed = new Date(`${previewDateIso}T10:00:00+02:00`);
    return Number.isNaN(parsed.getTime()) ? new Date() : parsed;
  }, [previewDateIso]);

  const livePreview = useMemo(
    () => resolveAcademicCountdown(form, simulatedNow),
    [form, simulatedNow]
  );

  return (
    <div className="p-4 sm:p-6 lg:p-8 space-y-6 max-w-5xl mx-auto">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-5 border-b border-slate-200">
        <div className="flex items-center gap-3">
          {onBack && (
            <button
              type="button"
              onClick={onBack}
              className="p-2 rounded-xl text-slate-500 hover:text-slate-800 hover:bg-slate-100 transition border border-slate-200 cursor-pointer"
              title="Back to Administrator Dashboard"
            >
              <ChevronLeft className="w-5 h-5" />
            </button>
          )}
          <div className="w-10 h-10 rounded-xl bg-[#13519C] text-white flex items-center justify-center shadow-xs shrink-0">
            <Calendar className="w-5 h-5" />
          </div>
          <div>
            <div className="flex items-center gap-2">
              <h1
                style={{ fontFamily: "'Afacad', sans-serif" }}
                className="text-2xl font-bold text-slate-900 tracking-tight"
              >
                Academic Calendar &amp; Landing Countdown Adjuster
              </h1>
              <span className="inline-flex items-center px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider bg-blue-50 text-[#13519C] border border-blue-200">
                Platform Owner
              </span>
            </div>
            <p className="text-xs text-slate-500 mt-0.5">
              Controls the automatic term-opening and exam-season countdown pill on the public landing page.
            </p>
          </div>
        </div>
      </div>

      {statusMsg && (
        <div
          data-testid="banner-calendar-saved"
          className="p-3.5 rounded-xl bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs font-semibold flex items-center gap-2"
        >
          <CheckCircle2 className="w-4 h-4 text-emerald-600 shrink-0" />
          <span>{statusMsg}</span>
        </div>
      )}

      {errorMsg && (
        <div className="p-3.5 rounded-xl bg-rose-50 border border-rose-200 text-rose-900 text-xs font-semibold flex items-center gap-2">
          <AlertTriangle className="w-4 h-4 text-rose-600 shrink-0" />
          <span>{errorMsg}</span>
        </div>
      )}

      {/* Live Preview Simulator Bar */}
      <div className="bg-gradient-to-r from-[#F3F8FF] to-[#E7F1FF] border border-[#CFE2FF] rounded-2xl p-4 sm:p-5 flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div className="space-y-1">
          <div className="text-[11px] font-bold uppercase tracking-wider text-[#13519C] flex items-center gap-1.5">
            <Clock className="w-3.5 h-3.5 text-[#FF8A00]" />
            <span>Landing Page Proof-Strip Preview</span>
          </div>
          <p className="text-xs text-slate-600">
            Test any date below to verify how the countdown transitions across holidays, terms, June exams, and Gr 12 finals.
          </p>
          <div className="pt-1.5 flex flex-wrap items-center gap-2">
            <input
              type="date"
              data-testid="input-calendar-preview-date"
              value={previewDateIso}
              onChange={(e) => setPreviewDateIso(e.target.value)}
              className="text-xs font-mono bg-white border border-slate-300 rounded-lg px-2.5 py-1.5 text-slate-800"
            />
            {[
              { label: 'Pre-Term 1', d: '2026-12-15' },
              { label: 'Term 1 Active', d: '2027-02-01' },
              { label: 'Autumn Break', d: '2027-03-25' },
              { label: 'Term 2 Pre-June', d: '2027-04-20' },
              { label: 'Term 4 Pre-Finals', d: '2027-10-10' },
            ].map((preset) => (
              <button
                key={preset.label}
                type="button"
                onClick={() => setPreviewDateIso(preset.d)}
                className="px-2.5 py-1 rounded-lg bg-white hover:bg-blue-50 border border-[#CFE2FF] text-[11px] font-semibold text-[#13519C] transition cursor-pointer"
              >
                {preset.label}
              </button>
            ))}
          </div>
        </div>

        {/* Exact Proof Strip Pillar Replica */}
        <div
          data-testid="preview-landing-countdown-card"
          className="bg-white rounded-2xl border border-[#D6E6FF] px-5 py-3.5 shadow-xs text-center min-w-[210px]"
        >
          <div
            style={{ fontFamily: "'Afacad', sans-serif" }}
            className="text-2xl sm:text-3xl font-bold text-[#FF7A00] tracking-tight leading-tight"
          >
            {livePreview.value}
          </div>
          <div className="mt-0.5 text-xs text-[#476082] font-semibold">{livePreview.caption}</div>
        </div>
      </div>

      {/* Term & Exam Date Form */}
      <form onSubmit={handleSave} className="bg-white rounded-2xl border border-slate-200 p-5 sm:p-6 shadow-xs space-y-6">
        {loading ? (
          <div className="py-8 text-center text-xs text-slate-500">Loading saved academic calendar...</div>
        ) : (
          <>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 pb-4 border-b border-slate-100">
              <div>
                <label className="text-xs font-bold text-slate-800 block mb-1">Academic Year</label>
                <input
                  type="number"
                  min="2026"
                  max="2035"
                  data-testid="input-academic-year"
                  value={form.academicYear}
                  onChange={(e) => handleField('academicYear', Number(e.target.value))}
                  className="w-full text-xs font-mono bg-slate-50 border border-slate-200 rounded-xl px-3 py-2 text-slate-900"
                />
              </div>
              <div>
                <label className="text-xs font-bold text-slate-800 block mb-1">
                  Following Year Term 1 Reopen ({Number(form.academicYear) + 1})
                </label>
                <input
                  type="date"
                  data-testid="input-next-year-term1-start"
                  value={form.nextYearTerm1Start}
                  onChange={(e) => handleField('nextYearTerm1Start', e.target.value)}
                  className="w-full text-xs font-mono bg-slate-50 border border-slate-200 rounded-xl px-3 py-2 text-slate-900"
                />
              </div>
            </div>

            <div className="space-y-4">
              {TERM_ROWS.map((row) => (
                <div
                  key={row.num}
                  className="rounded-xl border border-slate-200/90 bg-slate-50/60 p-4 space-y-3"
                >
                  <div className="font-bold text-sm text-slate-900 flex items-center justify-between">
                    <span>{row.title}</span>
                    <span className="text-[11px] font-mono text-[#13519C]">Term {row.num}</span>
                  </div>
                  <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
                    <div>
                      <label className="text-[11px] font-semibold text-slate-600 block mb-1">
                        Term {row.num} Opens
                      </label>
                      <input
                        type="date"
                        required
                        data-testid={`input-${row.startKey}`}
                        value={form[row.startKey]}
                        onChange={(e) => handleField(row.startKey, e.target.value)}
                        className="w-full text-xs font-mono bg-white border border-slate-200 rounded-xl px-3 py-2 text-slate-900"
                      />
                    </div>
                    <div>
                      <label className="text-[11px] font-semibold text-slate-600 block mb-1">
                        Term {row.num} Closes
                      </label>
                      <input
                        type="date"
                        required
                        data-testid={`input-${row.endKey}`}
                        value={form[row.endKey]}
                        onChange={(e) => handleField(row.endKey, e.target.value)}
                        className="w-full text-xs font-mono bg-white border border-slate-200 rounded-xl px-3 py-2 text-slate-900"
                      />
                    </div>
                    <div>
                      <label className="text-[11px] font-semibold text-slate-600 block mb-1">
                        Exam Window Start (Optional Override)
                      </label>
                      <input
                        type="date"
                        data-testid={`input-${row.examKey}`}
                        value={form[row.examKey]}
                        onChange={(e) => handleField(row.examKey, e.target.value)}
                        className="w-full text-xs font-mono bg-white border border-slate-200 rounded-xl px-3 py-2 text-slate-900"
                      />
                      <p className="text-[10px] text-slate-500 mt-1 leading-snug">{row.examHelp}</p>
                    </div>
                  </div>
                </div>
              ))}
            </div>

            <div className="pt-4 border-t border-slate-100 flex flex-wrap items-center justify-between gap-3">
              <button
                type="button"
                onClick={handleResetDefaults}
                className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-xs font-semibold text-slate-700 transition cursor-pointer"
              >
                <RotateCcw className="w-3.5 h-3.5" />
                <span>Reset to 2027 Defaults</span>
              </button>

              <button
                type="submit"
                disabled={saving || !isAuthorizedOwner}
                data-testid="btn-save-academic-calendar"
                className="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-[#13519C] hover:bg-[#0f3e77] disabled:opacity-50 text-white text-xs font-bold transition shadow-xs cursor-pointer"
              >
                <Save className="w-3.5 h-3.5" />
                <span>{saving ? 'Saving to Firestore...' : 'Save & Publish Live Dates'}</span>
              </button>
            </div>
          </>
        )}
      </form>
    </div>
  );
}

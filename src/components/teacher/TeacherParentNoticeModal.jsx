import React, { useState } from 'react';
import { Bell, Send, ShieldCheck, X } from 'lucide-react';
import {
  PULSE_TEMPLATES,
  dispatchTeacherParentNotice,
} from '../../services/parentPulseService';

const EDUCATOR_TEMPLATES = PULSE_TEMPLATES.filter((t) => t.id !== 'school_broadcast');

export default function TeacherParentNoticeModal({
  isOpen,
  onClose,
  db = null,
  currentUser,
  classes = [],
  initialTarget = null, // { className, subject, grade, topic, studentId, studentName, recipientCount }
  onDispatched,
}) {
  const defaultCls = classes[0] || {
    name: 'Grade 10 Accounting',
    subject: 'Accounting',
    grade: '10',
    studentCount: 28,
  };

  const [selectedTemplateId, setSelectedTemplateId] = useState('mastery_commendation');
  const [selectedClassName, setSelectedClassName] = useState(
    initialTarget?.className || defaultCls.name
  );
  const [topicFocus, setTopicFocus] = useState(
    initialTarget?.topic || 'Cash Receipts Journal & 15% VAT'
  );
  const [isSending, setIsSending] = useState(false);

  if (!isOpen) return null;

  const matchedCls =
    classes.find((c) => c.name === selectedClassName) || defaultCls;
  const activeTpl =
    EDUCATOR_TEMPLATES.find((t) => t.id === selectedTemplateId) || EDUCATOR_TEMPLATES[0];

  const targetStudentName = initialTarget?.studentName || null;
  const recipientCount = targetStudentName
    ? 1
    : matchedCls.students?.length || matchedCls.studentCount || 24;

  const previewTitle = activeTpl.titleTemplate
    .replace('{subject}', matchedCls.subject || 'Accounting')
    .replace('{studentName}', targetStudentName || 'Your Child');
  const previewBody = activeTpl.summaryTemplate
    .replace(/\{studentName\}/g, targetStudentName || 'Your Child')
    .replace(/\{subject\}/g, matchedCls.subject || 'Accounting')
    .replace(/\{className\}/g, matchedCls.name || 'Grade 10')
    .replace(/\{topic\}/g, topicFocus || 'Core Term Concepts');

  const handleDispatch = async (e) => {
    e.preventDefault();
    setIsSending(true);
    try {
      const record = await dispatchTeacherParentNotice(db, {
        teacherId: currentUser?.uid || 'teacher_portal',
        teacherName: currentUser?.name || 'Subject Educator',
        className: matchedCls.name,
        subject: matchedCls.subject,
        grade: matchedCls.grade,
        topic: topicFocus,
        studentId: initialTarget?.studentId || null,
        studentName: targetStudentName,
        templateId: selectedTemplateId,
        recipientCount,
      });
      if (onDispatched) {
        onDispatched(record);
      }
      onClose();
    } finally {
      setIsSending(false);
    }
  };

  return (
    <div
      data-testid="modal-teacher-parent-notice"
      className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/50 backdrop-blur-xs animate-in fade-in duration-200"
    >
      <div className="bg-white rounded-2xl border border-slate-200 shadow-2xl w-full max-w-lg overflow-hidden text-slate-900">
        {/* Header */}
        <div className="px-6 py-4 border-b border-slate-100 flex items-center justify-between bg-[#F8FAFC]">
          <div className="flex items-center gap-2.5">
            <div className="w-9 h-9 rounded-xl bg-[#13519C]/10 text-[#13519C] flex items-center justify-center">
              <Bell className="w-4 h-4" />
            </div>
            <div>
              <h3
                style={{ fontFamily: "'Afacad', sans-serif" }}
                className="text-lg font-bold text-slate-900"
              >
                Send In-App Parent Academic Notice
              </h3>
              <p className="text-[11px] text-slate-500">
                Delivered directly to linked Guardians&apos; Fundile Parent Inbox (POPIA Sec 35 Safe)
              </p>
            </div>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="text-slate-400 hover:text-slate-700 p-1 rounded-lg cursor-pointer"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        <form onSubmit={handleDispatch} className="p-6 space-y-4 text-xs">
          {/* Recipient Scope */}
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
            <div>
              <label className="block font-semibold text-slate-700 mb-1">
                Recipient Scope
              </label>
              {targetStudentName ? (
                <div className="px-3 py-2 rounded-xl bg-blue-50 border border-blue-200 text-[#13519C] font-bold">
                  {targetStudentName} (Guardian Inbox)
                </div>
              ) : (
                <select
                  value={selectedClassName}
                  onChange={(e) => setSelectedClassName(e.target.value)}
                  className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-white text-slate-800 font-semibold focus:outline-none focus:border-[#13519C]"
                >
                  {classes.length > 0 ? (
                    classes.map((c) => (
                      <option key={c.classId} value={c.name}>
                        {c.name} ({c.students?.length ?? c.studentCount} Guardians)
                      </option>
                    ))
                  ) : (
                    <option value={defaultCls.name}>{defaultCls.name}</option>
                  )}
                </select>
              )}
            </div>

            <div>
              <label className="block font-semibold text-slate-700 mb-1">
                Topic / Focus Area
              </label>
              <input
                type="text"
                value={topicFocus}
                onChange={(e) => setTopicFocus(e.target.value)}
                className="w-full px-3 py-2 rounded-xl border border-slate-200 bg-white text-slate-800 focus:outline-none focus:border-[#13519C]"
                placeholder="e.g. Quadratic Equations"
                required
              />
            </div>
          </div>

          {/* Preset Template Selector */}
          <div>
            <label className="block font-semibold text-slate-700 mb-1.5">
              Structured Notice Category (Zero Freeform Moderation Risk)
            </label>
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-2">
              {EDUCATOR_TEMPLATES.map((tpl) => (
                <button
                  key={tpl.id}
                  type="button"
                  onClick={() => setSelectedTemplateId(tpl.id)}
                  className={`p-2.5 rounded-xl border text-left font-semibold transition cursor-pointer ${
                    selectedTemplateId === tpl.id
                      ? 'border-[#13519C] bg-blue-50/70 text-[#13519C] ring-1 ring-[#13519C]/30'
                      : 'border-slate-200 bg-white text-slate-700 hover:bg-slate-50'
                  }`}
                >
                  {tpl.category}
                </button>
              ))}
            </div>
          </div>

          {/* Live Guardian Inbox Card Preview */}
          <div className="rounded-xl border border-slate-200 bg-[#F8FAFC] p-3.5 space-y-1.5">
            <div className="flex items-center justify-between text-[11px]">
              <span className="font-bold text-[#13519C]">Guardian Inbox Preview</span>
              <span className="inline-flex items-center gap-1 text-emerald-700 font-semibold">
                <ShieldCheck className="w-3.5 h-3.5" />
                1-Tap Parent Ack Enabled
              </span>
            </div>
            <p className="font-bold text-slate-900 text-xs">{previewTitle}</p>
            <p className="text-slate-600 leading-relaxed">{previewBody}</p>
          </div>

          <div className="pt-2 border-t border-slate-100 flex items-center justify-end gap-2">
            <button
              type="button"
              onClick={onClose}
              className="px-4 py-2 rounded-xl border border-slate-200 text-slate-600 hover:bg-slate-50 font-semibold cursor-pointer"
            >
              Cancel
            </button>
            <button
              type="submit"
              data-testid="btn-confirm-send-parent-notice"
              disabled={isSending}
              className="inline-flex items-center gap-1.5 px-5 py-2 rounded-xl bg-[#13519C] hover:bg-[#0f3e77] text-white font-bold shadow-xs transition cursor-pointer disabled:opacity-50"
            >
              <Send className="w-3.5 h-3.5" />
              <span>
                {isSending
                  ? 'Dispatching...'
                  : `Send to ${recipientCount} Guardian Inbox${recipientCount === 1 ? '' : 'es'}`}
              </span>
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

import React from 'react';
import {
  UserPlus,
  X,
  Info,
  AlertTriangle,
  RefreshCw,
  FileText,
  Printer,
  Download,
} from 'lucide-react';

export function AddChildModal({
  isOpen,
  onClose,
  addChildMode,
  setAddChildMode,
  addChildForm,
  setAddChildForm,
  addChildError,
  setAddChildError,
  isSubmittingChild,
  onSubmit,
}) {
  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/60 backdrop-blur-xs animate-in fade-in duration-200">
      <div className="bg-white border border-slate-200 rounded-2xl shadow-2xl max-w-md w-full overflow-hidden text-slate-900">
        {/* Modal Header */}
        <div className="p-5 border-b border-slate-100 flex items-center justify-between">
          <div className="flex items-center gap-2.5">
            <div className="w-9 h-9 rounded-xl bg-[#13519C]/10 text-[#13519C] flex items-center justify-center">
              <UserPlus className="w-4 h-4" />
            </div>
            <div>
              <h3 className="font-bold text-base text-slate-900 font-afacad">
                Link a Learner to Your Portal
              </h3>
              <p className="text-xs text-slate-500">
                Host a household child profile or redeem a 15-minute device code
              </p>
            </div>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="text-slate-400 hover:text-slate-600 p-1 rounded-lg"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        <form onSubmit={onSubmit} className="p-5 space-y-4 text-xs">
          <div className="flex rounded-xl bg-slate-100 p-1 gap-1">
            <button
              type="button"
              data-testid="tab-add-child-direct"
              onClick={() => {
                setAddChildMode('direct');
                setAddChildError('');
              }}
              className={`flex-1 py-1.5 px-2.5 rounded-lg text-xs font-bold transition cursor-pointer flex items-center justify-center gap-1.5 ${
                addChildMode === 'direct'
                  ? 'bg-white text-[#13519C] shadow-xs'
                  : 'text-slate-600 hover:text-slate-900'
              }`}
            >
              <span>🎒 Add Profile (Zero-Email)</span>
            </button>
            <button
              type="button"
              data-testid="tab-add-child-code"
              onClick={() => {
                setAddChildMode('code');
                setAddChildError('');
              }}
              className={`flex-1 py-1.5 px-2.5 rounded-lg text-xs font-bold transition cursor-pointer flex items-center justify-center gap-1.5 ${
                addChildMode === 'code'
                  ? 'bg-white text-[#13519C] shadow-xs'
                  : 'text-slate-600 hover:text-slate-900'
              }`}
            >
              <span>🔗 Link Device Code</span>
            </button>
          </div>

          {addChildMode === 'direct' ? (
            <>
              <div className="bg-blue-50 border border-blue-200/80 rounded-xl p-3 flex items-start gap-2.5 text-xs text-[#13519C]">
                <Info className="w-4 h-4 text-[#13519C] shrink-0 mt-0.5" />
                <div>
                  <p className="font-bold">Single-Account Household Hosting</p>
                  <p className="text-[11px] text-slate-600 mt-0.5 leading-snug">
                    Zero email required for your child. Their learning workspace is hosted securely under your Guardian account with 1-click switching.
                  </p>
                </div>
              </div>

              {addChildError && (
                <div className="p-3 rounded-xl bg-rose-50 border border-rose-200 text-rose-700 text-xs flex items-center gap-2">
                  <AlertTriangle className="w-4 h-4 shrink-0 text-rose-600" />
                  <span>{addChildError}</span>
                </div>
              )}

              <div>
                <label className="block font-semibold text-slate-700 mb-1">
                  Learner Full Name <span className="text-rose-500">*</span>
                </label>
                <input
                  type="text"
                  placeholder="e.g. Phindile Mncube"
                  data-testid="input-child-name-direct"
                  value={addChildForm.name}
                  onChange={(e) => setAddChildForm((prev) => ({ ...prev, name: e.target.value }))}
                  className="w-full px-3 py-2 rounded-xl border border-slate-300 focus:outline-none focus:border-[#13519C] text-sm text-slate-900"
                  required
                  autoFocus
                />
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                <div>
                  <label className="block font-semibold text-slate-700 mb-1">
                    Grade / Phase <span className="text-rose-500">*</span>
                  </label>
                  <select
                    value={addChildForm.grade}
                    data-testid="select-child-grade-direct"
                    onChange={(e) => setAddChildForm((prev) => ({ ...prev, grade: e.target.value }))}
                    className="w-full px-3 py-2 rounded-xl border border-slate-300 focus:outline-none focus:border-[#13519C] text-sm bg-white text-slate-900"
                  >
                    <option value="Grade 7 Senior Phase">Grade 7 Senior Phase</option>
                    <option value="Grade 8 Senior Phase">Grade 8 Senior Phase</option>
                    <option value="Grade 9 Senior Phase">Grade 9 Senior Phase</option>
                    <option value="Grade 10 FET">Grade 10 FET</option>
                    <option value="Grade 11 FET">Grade 11 FET</option>
                    <option value="Grade 12 Matric FET">Grade 12 Matric FET</option>
                  </select>
                </div>

                <div>
                  <label className="block font-semibold text-slate-700 mb-1">
                    School Name <span className="text-slate-400 font-normal">(Optional)</span>
                  </label>
                  <input
                    type="text"
                    placeholder="e.g. Westville High"
                    value={addChildForm.school}
                    onChange={(e) => setAddChildForm((prev) => ({ ...prev, school: e.target.value }))}
                    className="w-full px-3 py-2 rounded-xl border border-slate-300 focus:outline-none focus:border-[#13519C] text-sm text-slate-900"
                  />
                </div>
              </div>
            </>
          ) : (
            <>
              <div className="bg-amber-50 border border-amber-300/80 rounded-xl p-3 flex items-start gap-2.5 text-xs text-amber-900">
                <AlertTriangle className="w-4 h-4 text-amber-600 shrink-0 mt-0.5" />
                <div>
                  <p className="font-bold">Confidential One-Time Linking Handshake</p>
                  <p className="text-[11px] text-amber-800 mt-0.5 leading-snug">
                    Link passcodes expire after <strong>15 minutes</strong> and burn on first use to safeguard minor data privacy (POPIA Sec 35).
                  </p>
                </div>
              </div>

              {addChildError && (
                <div className="p-3 rounded-xl bg-rose-50 border border-rose-200 text-rose-700 text-xs flex items-center gap-2">
                  <AlertTriangle className="w-4 h-4 shrink-0 text-rose-600" />
                  <span>{addChildError}</span>
                </div>
              )}

              <div>
                <label className="block font-semibold text-slate-700 mb-1">
                  6-Character Learner Link Code <span className="text-rose-500">*</span>
                </label>
                <input
                  type="text"
                  placeholder="e.g. LNK-PAR8M4"
                  maxLength={10}
                  data-testid="input-child-link-code"
                  value={addChildForm.linkCode}
                  onChange={(e) =>
                    setAddChildForm((prev) => ({ ...prev, linkCode: e.target.value.toUpperCase() }))
                  }
                  className="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 focus:outline-none focus:border-[#13519C] font-mono text-base font-bold tracking-widest uppercase text-slate-900 bg-slate-50/50"
                  required
                  autoFocus
                />
              </div>

              <div>
                <label className="block font-semibold text-slate-700 mb-1">
                  Learner Full Name <span className="text-slate-400 font-normal">(Optional)</span>
                </label>
                <input
                  type="text"
                  placeholder="e.g. Phindile Mncube"
                  value={addChildForm.name}
                  onChange={(e) => setAddChildForm((prev) => ({ ...prev, name: e.target.value }))}
                  className="w-full px-3 py-2 rounded-xl border border-slate-300 focus:outline-none focus:border-[#13519C] text-sm"
                />
              </div>
            </>
          )}

          <div className="pt-2 flex items-center justify-end gap-2 border-t border-slate-100">
            <button
              type="button"
              onClick={onClose}
              className="px-4 py-2 rounded-xl border border-slate-300 text-slate-600 hover:bg-slate-50 font-semibold cursor-pointer"
              disabled={isSubmittingChild}
            >
              Cancel
            </button>
            <button
              type="submit"
              data-testid="btn-submit-add-child"
              disabled={isSubmittingChild}
              className="px-5 py-2 rounded-xl bg-[#13519C] hover:bg-[#0f3e77] disabled:opacity-50 text-white font-semibold shadow-xs cursor-pointer flex items-center gap-1.5"
            >
              {isSubmittingChild ? (
                <>
                  <RefreshCw className="w-3.5 h-3.5 animate-spin" />
                  <span>{addChildMode === 'direct' ? 'Creating...' : 'Verifying...'}</span>
                </>
              ) : (
                <span>{addChildMode === 'direct' ? 'Create Learner Profile' : 'Connect Learner'}</span>
              )}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

export function TaxInvoiceModal({
  isOpen,
  onClose,
  parentName,
  parentEmail,
  learnersList = [],
  onDownloadToast,
}) {
  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/60 backdrop-blur-xs animate-in fade-in duration-200">
      <div className="bg-white border border-slate-200 rounded-2xl shadow-2xl max-w-2xl w-full overflow-hidden text-slate-900 max-h-[90vh] flex flex-col">
        <div className="p-4 sm:p-5 border-b border-slate-200 flex items-center justify-between bg-slate-50">
          <div className="flex items-center gap-2">
            <FileText className="w-5 h-5 text-[#13519C]" />
            <h3 className="font-bold text-base text-slate-900 font-afacad">
              Official SARS Tax Invoice &amp; Receipt
            </h3>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="text-slate-400 hover:text-slate-600 p-1 rounded-lg"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        <div className="p-6 overflow-y-auto space-y-6 text-xs text-slate-700 font-sans" id="printable-tax-invoice">
          <div className="flex justify-between items-start border-b border-slate-200 pb-5">
            <div>
              <h4 className="text-xl font-black text-[#13519C] font-mono tracking-tight">FUNDILE</h4>
              <p className="text-[11px] text-slate-500 font-medium">Fundile Learning Technologies (Pty) Ltd</p>
              <p className="text-[11px] text-slate-500">100% Aligned with South African National Curriculum Standards</p>
            </div>
            <div className="text-right">
              <span className="px-2.5 py-1 rounded bg-emerald-100 text-emerald-800 text-[11px] font-bold uppercase tracking-wider">
                Paid in Full
              </span>
              <div className="mt-2 text-slate-900 font-bold font-mono text-sm">
                TAX INVOICE #INV-2026-TERM
              </div>
              <p className="text-[11px] text-slate-500">Term Pass (3 Months • R150.00)</p>
            </div>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 bg-slate-50 p-4 rounded-xl border border-slate-200">
            <div>
              <span className="text-[11px] font-bold uppercase text-slate-600">Billed To (Guardian):</span>
              <p className="font-bold text-slate-900 text-sm mt-0.5">{parentName}</p>
              {parentEmail && <p className="text-slate-600">{parentEmail}</p>}
            </div>
            <div>
              <span className="text-[11px] font-bold uppercase text-slate-600">Covered Learners:</span>
              {learnersList.map((l) => (
                <p key={l.id} className="text-slate-800 font-medium mt-0.5">
                  • {l.name} ({l.grade})
                </p>
              ))}
            </div>
          </div>

          <div className="border-t border-slate-200 pt-3 space-y-1.5 text-right font-mono">
            <div className="flex justify-between text-xs text-slate-600">
              <span>Subtotal (Excl. VAT):</span>
              <span>R130.43</span>
            </div>
            <div className="flex justify-between text-xs text-slate-600">
              <span>Value Added Tax (15% VAT):</span>
              <span>R19.57</span>
            </div>
            <div className="flex justify-between text-sm font-bold text-slate-900 border-t border-slate-200 pt-2">
              <span>Total Paid (ZAR):</span>
              <span className="text-[#13519C]">R150.00</span>
            </div>
          </div>
        </div>

        <div className="p-4 bg-slate-50 border-t border-slate-200 flex items-center justify-between">
          <span className="text-xs text-slate-500 font-mono">Status: Verified Complete</span>
          <div className="flex items-center gap-2">
            <button
              type="button"
              onClick={() => window.print()}
              className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-white border border-slate-300 hover:bg-slate-100 text-xs font-semibold text-slate-700 transition cursor-pointer"
            >
              <Printer className="w-3.5 h-3.5" />
              <span>Print Receipt</span>
            </button>
            <button
              type="button"
              onClick={() => {
                onDownloadToast('📄 Official tax invoice PDF downloaded.');
                onClose();
              }}
              className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-[#13519C] hover:bg-[#0f3e77] text-white text-xs font-semibold transition cursor-pointer"
            >
              <Download className="w-3.5 h-3.5" />
              <span>Download PDF</span>
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}

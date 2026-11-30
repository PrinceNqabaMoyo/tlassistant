import React from 'react';
import { FileCheck, Check } from 'lucide-react';
import DiagramRenderer from '../../workspace/shared/mathx/DiagramRenderer';
import MathText from '../../workspace/shared/mathx/MathText';

export default function WorkbenchDiagramReviewPanel({
  filteredArchetypes,
  selectedGrade,
  setSelectedGrade,
  selectedDiagramMaster,
  setSelectedDiagramMaster,
  diagramMasters,
  loadingCatalog,
  selectedArchetype,
  setSelectedArchetype,
  selectedTopic,
  setSelectedTopic,
  seed,
  setSeed,
  handleGenerate,
  verdict,
  setVerdict,
  handleSaveReview,
  savingReview,
  activeQuestion,
  workbenchAllowViewSwitch,
  setWorkbenchAllowViewSwitch,
}) {
  return (
    <main className="max-w-7xl mx-auto px-6 py-6 grid grid-cols-1 lg:grid-cols-12 gap-6">
      {/* LEFT COLUMN: Diagram Catalogue & Review Desk (4 cols) */}
      <div className="lg:col-span-4 space-y-5">
        <div className="bg-white rounded-xl border border-slate-200 p-4 shadow-sm">
          <div className="flex items-center justify-between mb-3 border-b border-slate-100 pb-2">
            <span className="font-bold text-xs text-slate-800">Visual Diagram Catalogue</span>
            <span className="text-[11px] font-mono text-slate-500">{filteredArchetypes.length} plates</span>
          </div>

          {/* Grade filter buttons (AUD-04 verified) */}
          <div className="mb-2.5">
            <label className="block text-xs font-medium text-slate-600 mb-1">Grade Filter</label>
            <div className="grid grid-cols-7 gap-1">
              {['all', '7', '8', '9', '10', '11', '12'].map((g) => (
                <button
                  key={g}
                  type="button"
                  data-testid={`btn-workbench-grade-${g}`}
                  onClick={() => setSelectedGrade(g === 'all' ? 'ALL' : g)}
                  className={`py-1 text-xs rounded font-medium transition cursor-pointer ${
                    selectedGrade === (g === 'all' ? 'ALL' : g)
                      ? 'bg-blue-600 text-white shadow-2xs font-bold'
                      : 'bg-slate-100 text-slate-700 hover:bg-slate-200'
                  }`}
                >
                  {g === 'all' ? 'All' : `G${g}`}
                </button>
              ))}
            </div>
          </div>

          <div className="mb-2.5">
            <label className="block text-xs font-medium text-slate-600 mb-1">Diagram Master Plate</label>
            <select
              value={selectedDiagramMaster}
              onChange={(e) => setSelectedDiagramMaster(e.target.value)}
              className="w-full text-xs rounded-lg border border-slate-200 bg-white px-3 py-2 text-slate-800 focus:outline-none focus:ring-2 focus:ring-blue-500"
            >
              <option value="ALL">All 47 Diagram Masters</option>
              {diagramMasters.map((m) => (
                <option key={m.diagram_id} value={m.diagram_id}>
                  {m.title} ({m.archetypes?.length || 1} arch)
                </option>
              ))}
            </select>
          </div>

          <div className="max-h-80 overflow-y-auto space-y-1.5 pr-1 border-t border-slate-100 pt-2">
            {loadingCatalog ? (
              <div className="py-8 text-center text-xs text-slate-500">Loading catalog...</div>
            ) : filteredArchetypes.length === 0 ? (
              <div className="py-6 text-center text-xs text-slate-500">No matching archetypes found</div>
            ) : (
              filteredArchetypes.map((item) => {
                const isSelected = selectedArchetype?.archetype_id === item.archetype_id;
                return (
                  <button
                    key={item.archetype_id}
                    data-testid={`archetype-item-${item.archetype_id}`}
                    type="button"
                    onClick={() => {
                      setSelectedArchetype(item);
                      setSelectedTopic(item.topic);
                      handleGenerate(seed, item);
                    }}
                    className={`w-full text-left p-2.5 rounded-lg text-xs transition border cursor-pointer ${
                      isSelected
                        ? 'bg-blue-50/80 border-blue-300 ring-1 ring-blue-400 shadow-xs'
                        : 'border-slate-100 hover:bg-slate-50 text-slate-700'
                    }`}
                  >
                    <div className="flex items-center justify-between gap-1 mb-1">
                      <span className="font-mono font-bold text-blue-900 truncate">{item.archetype_id}</span>
                      <span className="px-1.5 py-0.2 rounded text-[10px] font-semibold bg-slate-100 text-slate-500">
                        {item.verdict || 'PENDING'}
                      </span>
                    </div>
                    <div className="font-medium text-slate-800 line-clamp-1 mb-1">{item.title}</div>
                    <div className="flex flex-wrap items-center gap-1.5 text-[10px] text-slate-500">
                      <span className="px-1.5 py-0.5 rounded bg-slate-100 text-slate-700 font-medium">
                        {item.subject} Gr {item.grade}
                      </span>
                      <span className="px-1.5 py-0.5 rounded bg-blue-50 text-blue-700 font-mono">
                        {item.view} view
                      </span>
                    </div>
                  </button>
                );
              })
            )}
          </div>
        </div>

        {/* Seed Controls in Diagram Desk */}
        <div className="bg-white rounded-xl border border-slate-200 p-4 shadow-sm space-y-3">
          <label className="block text-xs font-medium text-slate-600">PRNG Seed</label>
          <input
            type="number"
            value={seed}
            onChange={(e) => setSeed(Number(e.target.value))}
            className="w-full px-3 py-2 text-xs font-mono rounded-lg border border-slate-200"
          />
          <button
            type="button"
            data-testid="btn-vet-generate"
            onClick={() => handleGenerate(seed, selectedArchetype, selectedTopic)}
            className="w-full py-2 bg-blue-600 text-white rounded-lg text-xs font-semibold hover:bg-blue-700 transition cursor-pointer"
          >
            {selectedArchetype ? `Generate ${selectedArchetype.archetype_id}` : 'Generate Live Question'}
          </button>
        </div>

        {/* Super Admin Vetting Verdict Desk */}
        <div className="bg-white rounded-xl border border-slate-200 p-4 shadow-sm space-y-3.5">
          <h2 className="text-sm font-semibold uppercase tracking-wider text-slate-600 flex items-center gap-1.5">
            <FileCheck className="w-4 h-4 text-emerald-600" /> Super Admin Vetting Verdict
          </h2>
          <div className="grid grid-cols-3 gap-1.5">
            {[
              { id: 'CERTIFIED', label: 'Certified', bg: 'bg-emerald-600', active: verdict === 'CERTIFIED' },
              { id: 'NEEDS_ADJUSTMENT', label: 'Needs Fix', bg: 'bg-amber-600', active: verdict === 'NEEDS_ADJUSTMENT' },
              { id: 'REJECTED', label: 'Rejected', bg: 'bg-red-600', active: verdict === 'REJECTED' },
            ].map((btn) => (
              <button
                key={btn.id}
                type="button"
                onClick={() => setVerdict(btn.id)}
                className={`py-1.5 text-xs rounded-lg font-medium transition text-center cursor-pointer ${
                  btn.active ? `${btn.bg} text-white shadow-sm` : 'bg-slate-100 text-slate-700 hover:bg-slate-200'
                }`}
              >
                {btn.label}
              </button>
            ))}
          </div>
          <button
            type="button"
            data-testid="btn-save-vetting"
            onClick={handleSaveReview}
            disabled={savingReview || (!selectedArchetype && !selectedTopic)}
            className="w-full py-2 px-4 bg-emerald-600 hover:bg-emerald-700 text-white rounded-lg text-xs font-semibold shadow-sm transition flex items-center justify-center gap-1.5 disabled:opacity-50 cursor-pointer"
          >
            <Check className="w-4 h-4" />
            {savingReview ? 'Persisting to Firestore...' : 'Save Vetting Verdict'}
          </button>
        </div>
      </div>

      {/* RIGHT COLUMN: Question & Diagram Canvas (8 cols) */}
      <div className="lg:col-span-8 space-y-6">
        {activeQuestion && (
          <div className="bg-white rounded-xl border border-slate-200 p-5 shadow-sm space-y-4">
            <div className="flex items-center justify-between pb-3 border-b border-slate-100">
              <span className="font-mono text-xs font-bold text-blue-900">
                {selectedArchetype?.archetype_id || selectedTopic}
              </span>
              <div className="flex items-center gap-2">
                <button
                  type="button"
                  data-testid="btn-toggle-workbench-view-mode"
                  onClick={() => setWorkbenchAllowViewSwitch(!workbenchAllowViewSwitch)}
                  className="px-2.5 py-1 rounded bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-medium transition cursor-pointer"
                >
                  {workbenchAllowViewSwitch ? 'Lock View' : 'Multi-View Switcher'}
                </button>
                <span className="px-2.5 py-1 rounded bg-blue-50 text-blue-700 text-xs font-semibold">
                  Seed: {seed}
                </span>
              </div>
            </div>
            <div className="text-sm leading-relaxed text-slate-800">
              <MathText text={activeQuestion.prompt || activeQuestion.question || ''} />
            </div>
            {(activeQuestion.diagram_spec || activeQuestion.diagram) && (
              <div data-testid="workbench-diagram-container" className="mt-4 pt-4 border-t border-slate-100">
                <DiagramRenderer
                  spec={activeQuestion.diagram_spec || activeQuestion.diagram}
                  selectedPin={null}
                  onPinClick={() => {}}
                  allowViewSwitch={workbenchAllowViewSwitch}
                />
              </div>
            )}
          </div>
        )}
      </div>
    </main>
  );
}

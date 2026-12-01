import React, { useState, useEffect, useMemo } from 'react';
import {
  Landmark,
  Scale,
  TrendingUp,
  Layers,
  Sliders,
  Calculator,
  CheckCircle2,
  AlertCircle,
  ArrowRightLeft,
} from 'lucide-react';

function fmtSaRand(val) {
  const num = Number(val || 0);
  const abs = Math.abs(num);
  const [intPart, decPart] = abs.toFixed(2).split('.');
  const grouped = intPart.replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
  return `${num < 0 ? '-' : ''}R ${grouped},${decPart}`;
}

const T_ACCOUNT_SCENARIOS = [
  {
    id: 'crj_vat',
    label: 'Cash Sales with 15% Output VAT (CRJ)',
    drAccount: 'Bank (Asset +)',
    drAmount: 11500,
    crAccounts: [
      { name: 'Sales (Income → OE +)', amount: 10000 },
      { name: 'Output VAT (Liability +)', amount: 1500 },
    ],
    deltaA: +11500,
    deltaOE: +10000,
    deltaL: +1500,
    rule: 'Debit Bank with full cash received (115%); Credit Sales (100/115) and Output VAT payable to SARS (15/115).',
  },
  {
    id: 'cpj_stock',
    label: 'EFT Trading Stock Purchase with 15% Input VAT (CPJ)',
    drAccount: 'Trading Stock (R10 000) + Input VAT (R1 500)',
    drAmount: 11500,
    crAccounts: [{ name: 'Bank (Asset −)', amount: 11500 }],
    deltaA: -1500,
    deltaOE: 0,
    deltaL: -1500,
    rule: 'Asset swap & Input VAT claim: Trading Stock increases (+R10 000), SARS VAT liability decreases (−R1 500), Bank decreases (−R11 500).',
  },
  {
    id: 'dj_credit',
    label: 'Credit Sale at 50% Mark-Up on Cost (DJ)',
    drAccount: 'Debtors Control (R9 000) & Cost of Sales (R6 000)',
    drAmount: 15000,
    crAccounts: [
      { name: 'Sales (Income → OE +)', amount: 9000 },
      { name: 'Trading Stock (Asset −)', amount: 6000 },
    ],
    deltaA: +3000,
    deltaOE: +3000,
    deltaL: 0,
    rule: 'Two simultaneous double entries in DJ: Selling price (Dr Debtors, Cr Sales) and Cost transfer (Dr Cost of Sales, Cr Trading Stock).',
  },
  {
    id: 'cj_credit',
    label: 'Credit Purchase of Stock & Equipment (CJ)',
    drAccount: 'Trading Stock (R12 000) & Equipment (R4 500)',
    drAmount: 16500,
    crAccounts: [{ name: 'Creditors Control (Liability +)', amount: 16500 }],
    deltaA: +16500,
    deltaOE: 0,
    deltaL: +16500,
    rule: 'Debit Assets acquired net of trade discount; Credit Creditors Control for the total liability owed to suppliers.',
  },
];

/**
 * CommerceAndAccountingAtlasAid — Question-Coupled Accounting & EMS Companion Lab.
 *
 * Strictly focused on Accounting & EMS Financial Literacy (Grades 7–12):
 * - Automatically detects active question context (VAT, Journals/Ledgers, Equation, Ratios/Indicators)
 *   without reading `correct_map` (zero answer leaks).
 * - Zero unrelated Business Studies PESTLE / verbal case-study filler.
 */
export default function CommerceAndAccountingAtlasAid({ activeQuestion = null, grade = 10 }) {
  const questionContext = useMemo(() => {
    const headers = Array.isArray(activeQuestion?.headers)
      ? activeQuestion.headers
      : Array.isArray(activeQuestion?.journal?.headers)
      ? activeQuestion.journal.headers
      : [];
    const title = String(
      activeQuestion?.journal?.title_fields?.[0]?.value ||
        activeQuestion?.title ||
        activeQuestion?.topic ||
        'Accounting Stationery'
    );
    const blob = `${title} ${headers.join(' ')} ${activeQuestion?.subskill || ''}`.toLowerCase();

    let focusTool = 'vat_markup';
    let defaultScenario = 'crj_vat';
    if (blob.includes('ratio') || blob.includes('indicator') || blob.includes('acid') || blob.includes('equation')) {
      focusTool = 'equation_ratios';
    } else if (blob.includes('cpj') || blob.includes('cash payments') || blob.includes('input vat')) {
      focusTool = 't_accounts';
      defaultScenario = 'cpj_stock';
    } else if (blob.includes('debtors journal') || blob.includes('mark-up') || blob.includes('markup')) {
      focusTool = 'vat_markup';
      defaultScenario = 'dj_credit';
    } else if (blob.includes('creditors') || blob.includes('trade discount')) {
      focusTool = 't_accounts';
      defaultScenario = 'cj_credit';
    } else if (blob.includes('ledger') || blob.includes('trial balance')) {
      focusTool = 't_accounts';
    }

    return {
      title,
      headers,
      focusTool,
      defaultScenario,
    };
  }, [activeQuestion]);

  const [activeTool, setActiveTool] = useState(questionContext.focusTool);
  const [selectedTxId, setSelectedTxId] = useState(questionContext.defaultScenario);

  useEffect(() => {
    setActiveTool(questionContext.focusTool);
    setSelectedTxId(questionContext.defaultScenario);
  }, [questionContext.focusTool, questionContext.defaultScenario, activeQuestion?.id]);

  // Tool 1: 15% VAT & Mark-up Split State (uses clean sandbox numbers so active question answers never leak)
  const [vatAmountInput, setVatAmountInput] = useState(11500);
  const [vatBasis, setVatBasis] = useState('inclusive'); // 'inclusive' | 'exclusive'
  const [markupCost, setMarkupCost] = useState(8000);
  const [markupPct, setMarkupPct] = useState(50);

  const exclVal = vatBasis === 'inclusive' ? (vatAmountInput * 100) / 115 : vatAmountInput;
  const vatComponent = vatBasis === 'inclusive' ? (vatAmountInput * 15) / 115 : vatAmountInput * 0.15;
  const inclVal = vatBasis === 'inclusive' ? vatAmountInput : vatAmountInput * 1.15;

  const grossProfitVal = (markupCost * markupPct) / 100;
  const sellingPriceVal = markupCost + grossProfitVal;

  // Tool 2: T-Account Scenario
  const activeTx = T_ACCOUNT_SCENARIOS.find((s) => s.id === selectedTxId) || T_ACCOUNT_SCENARIOS[0];

  // Tool 3: Accounting Equation & Liquidity Ratios
  const [assetVal, setAssetVal] = useState(240000);
  const [equityVal, setEquityVal] = useState(140000);
  const [liabVal, setLiabVal] = useState(100000);
  const [inventorySharePct, setInventorySharePct] = useState(35);

  const equationBalanced = Math.abs(assetVal - (equityVal + liabVal)) < 1;
  const currentLiabilities = Math.max(20000, Math.round(liabVal * 0.6));
  const currentAssets = Math.round(assetVal * 0.55);
  const inventoryVal = Math.round((currentAssets * inventorySharePct) / 100);
  const currentRatio = (currentAssets / currentLiabilities).toFixed(2).replace('.', ',');
  const acidTestRatio = ((currentAssets - inventoryVal) / currentLiabilities).toFixed(2).replace('.', ',');

  return (
    <div
      data-testid="commerce-accounting-atlas-aid"
      className="flex flex-col h-full bg-slate-50 text-slate-800 font-sans rounded-xl border border-slate-200 overflow-hidden"
    >
      {/* Question-Coupled Header */}
      <div className="p-3.5 bg-white border-b border-slate-200 space-y-2.5">
        <div className="flex items-start justify-between gap-2">
          <div className="flex items-center gap-2.5 min-w-0">
            <div className="p-2 bg-emerald-50 text-emerald-700 rounded-xl border border-emerald-200 shrink-0">
              <Landmark className="w-4 h-4" />
            </div>
            <div className="min-w-0">
              <div className="flex items-center gap-1.5 flex-wrap">
                <span className="text-[10px] font-bold uppercase tracking-wider text-emerald-800 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200 font-mono">
                  Grade {grade || 10} Accounting Lab
                </span>
                <span className="text-[10px] text-slate-500 truncate">
                   Coupled to: {questionContext.title}
                </span>
              </div>
              <h2 className="text-sm font-bold text-slate-900 leading-tight mt-0.5">
                Double-Entry T-Accounts, 15% VAT &amp; Equation Sandbox
              </h2>
            </div>
          </div>
        </div>

        {questionContext.headers.length > 0 && (
          <div className="flex items-center gap-1.5 flex-wrap text-[10px]">
            <span className="font-bold text-slate-500 uppercase font-mono">Active Columns:</span>
            {questionContext.headers.slice(0, 7).map((h, idx) => (
              <span
                key={idx}
                className="px-2 py-0.5 rounded bg-slate-100 border border-slate-200 text-slate-700 font-semibold"
              >
                {h}
              </span>
            ))}
          </div>
        )}

        {/* 3 Focused Quantitative Accounting Tabs */}
        <div className="grid grid-cols-3 gap-1.5 bg-slate-100 p-1 rounded-xl border border-slate-200 text-[11px] font-bold">
          <button
            type="button"
            data-testid="acc-lab-tab-vat"
            onClick={() => setActiveTool('vat_markup')}
            className={`py-1.5 px-2 rounded-lg transition cursor-pointer flex items-center justify-center gap-1 ${
              activeTool === 'vat_markup'
                ? 'bg-white text-[#13519C] shadow-2xs'
                : 'text-slate-600 hover:text-slate-900'
            }`}
          >
            <Calculator className="w-3.5 h-3.5 shrink-0" />
            <span className="truncate">15% VAT &amp; Mark-Up</span>
          </button>
          <button
            type="button"
            data-testid="acc-lab-tab-taccounts"
            onClick={() => setActiveTool('t_accounts')}
            className={`py-1.5 px-2 rounded-lg transition cursor-pointer flex items-center justify-center gap-1 ${
              activeTool === 't_accounts'
                ? 'bg-white text-[#13519C] shadow-2xs'
                : 'text-slate-600 hover:text-slate-900'
            }`}
          >
            <ArrowRightLeft className="w-3.5 h-3.5 shrink-0" />
            <span className="truncate">T-Accounts (DEAD CLIC)</span>
          </button>
          <button
            type="button"
            data-testid="acc-lab-tab-equation"
            onClick={() => setActiveTool('equation_ratios')}
            className={`py-1.5 px-2 rounded-lg transition cursor-pointer flex items-center justify-center gap-1 ${
              activeTool === 'equation_ratios'
                ? 'bg-white text-[#13519C] shadow-2xs'
                : 'text-slate-600 hover:text-slate-900'
            }`}
          >
            <Scale className="w-3.5 h-3.5 shrink-0" />
            <span className="truncate">A = OE + L &amp; Ratios</span>
          </button>
        </div>
      </div>

      {/* Active Tool Body */}
      <div className="flex-1 overflow-y-auto p-4 space-y-4">
        {activeTool === 'vat_markup' && (
          <>
            {/* 15% VAT Fraction Visualizer */}
            <div className="bg-white p-4 rounded-xl border border-slate-200 shadow-2xs space-y-3">
              <div className="flex items-center justify-between gap-2 flex-wrap">
                <h3 className="text-xs font-bold text-slate-900 uppercase tracking-wider">
                  South African 15% VAT Fraction Visualizer (100 : 15 : 115)
                </h3>
                <div className="flex bg-slate-100 p-0.5 rounded-lg border border-slate-200 text-[11px] font-bold">
                  <button
                    type="button"
                    onClick={() => setVatBasis('inclusive')}
                    className={`px-2.5 py-1 rounded-md cursor-pointer ${
                      vatBasis === 'inclusive' ? 'bg-[#13519C] text-white' : 'text-slate-600'
                    }`}
                  >
                    Given Inclusive (115%)
                  </button>
                  <button
                    type="button"
                    onClick={() => setVatBasis('exclusive')}
                    className={`px-2.5 py-1 rounded-md cursor-pointer ${
                      vatBasis === 'exclusive' ? 'bg-[#13519C] text-white' : 'text-slate-600'
                    }`}
                  >
                    Given Exclusive (100%)
                  </button>
                </div>
              </div>

              <div className="flex items-center gap-3">
                <label className="text-xs font-semibold text-slate-700 shrink-0">
                  Sandbox Amount (R):
                </label>
                <input
                  type="range"
                  min="1150"
                  max="57500"
                  step="575"
                  value={vatAmountInput}
                  onChange={(e) => setVatAmountInput(Number(e.target.value))}
                  className="flex-1 accent-[#13519C] cursor-pointer"
                />
                <span className="font-mono text-xs font-bold text-[#13519C] w-28 text-right">
                  {fmtSaRand(vatAmountInput)}
                </span>
              </div>

              {/* Proportional 100 / 15 Visual Bar */}
              <div className="w-full h-7 rounded-lg overflow-hidden flex border border-slate-300 text-[11px] font-mono font-bold">
                <div
                  style={{ width: `${(100 / 115) * 100}%` }}
                  className="bg-blue-600 text-white flex items-center justify-center px-2 truncate"
                >
                  Exclusive (100/115)
                </div>
                <div
                  style={{ width: `${(15 / 115) * 100}%` }}
                  className="bg-amber-500 text-slate-950 flex items-center justify-center px-1 truncate"
                >
                  15%
                </div>
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-3 gap-2.5 text-xs">
                <div className="p-2.5 rounded-lg bg-blue-50 border border-blue-200">
                  <div className="text-[10px] font-bold text-blue-900 uppercase">VAT-Exclusive (100%)</div>
                  <div className="text-sm font-mono font-extrabold text-blue-950 mt-0.5">{fmtSaRand(exclVal)}</div>
                  <div className="text-[10px] text-blue-700 font-mono mt-0.5">
                    {vatBasis === 'inclusive' ? 'Incl × 100 ÷ 115' : 'Given Base'}
                  </div>
                </div>
                <div className="p-2.5 rounded-lg bg-amber-50 border border-amber-200">
                  <div className="text-[10px] font-bold text-amber-900 uppercase">15% VAT Component</div>
                  <div className="text-sm font-mono font-extrabold text-amber-950 mt-0.5">{fmtSaRand(vatComponent)}</div>
                  <div className="text-[10px] text-amber-800 font-mono mt-0.5">
                    {vatBasis === 'inclusive' ? 'Incl × 15 ÷ 115' : 'Excl × 15%'}
                  </div>
                </div>
                <div className="p-2.5 rounded-lg bg-emerald-50 border border-emerald-200">
                  <div className="text-[10px] font-bold text-emerald-900 uppercase">VAT-Inclusive (115%)</div>
                  <div className="text-sm font-mono font-extrabold text-emerald-950 mt-0.5">{fmtSaRand(inclVal)}</div>
                  <div className="text-[10px] text-emerald-800 font-mono mt-0.5">
                    {vatBasis === 'inclusive' ? 'Given Total' : 'Excl × 115 ÷ 100'}
                  </div>
                </div>
              </div>
            </div>

            {/* Profit Mark-Up on Cost Visualizer */}
            <div className="bg-white p-4 rounded-xl border border-slate-200 shadow-2xs space-y-3">
              <h3 className="text-xs font-bold text-slate-900 uppercase tracking-wider flex items-center gap-1.5">
                <TrendingUp className="w-4 h-4 text-emerald-600" /> Cost of Sales vs. Profit Mark-Up Split
              </h3>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                <div>
                  <label className="text-[11px] font-bold text-slate-700 flex justify-between">
                    <span>Cost Price (100%):</span>
                    <span className="font-mono text-slate-900">{fmtSaRand(markupCost)}</span>
                  </label>
                  <input
                    type="range"
                    min="2000"
                    max="30000"
                    step="1000"
                    value={markupCost}
                    onChange={(e) => setMarkupCost(Number(e.target.value))}
                    className="w-full accent-emerald-600 mt-1 cursor-pointer"
                  />
                </div>
                <div>
                  <label className="text-[11px] font-bold text-slate-700 flex justify-between">
                    <span>Mark-Up on Cost:</span>
                    <span className="font-mono text-emerald-700">{markupPct}%</span>
                  </label>
                  <input
                    type="range"
                    min="20"
                    max="100"
                    step="5"
                    value={markupPct}
                    onChange={(e) => setMarkupPct(Number(e.target.value))}
                    className="w-full accent-emerald-600 mt-1 cursor-pointer"
                  />
                </div>
              </div>
              <div className="p-2.5 rounded-lg bg-slate-50 border border-slate-200 text-xs font-mono flex flex-wrap items-center justify-between gap-2">
                <span>Selling Price = {fmtSaRand(sellingPriceVal)} ({100 + markupPct}%)</span>
                <span className="text-[#13519C] font-bold">
                  Reverse: Cost = SP × 100 ÷ {100 + markupPct} = {fmtSaRand(markupCost)}
                </span>
              </div>
            </div>
          </>
        )}

        {activeTool === 't_accounts' && (
          <div className="space-y-3">
            <div className="bg-white p-4 rounded-xl border border-slate-200 shadow-2xs space-y-3">
              <label className="text-[11px] font-bold uppercase tracking-wider text-slate-600 block">
                Select Transaction Archetype to Trace Double-Entry:
              </label>
              <select
                value={selectedTxId}
                onChange={(e) => setSelectedTxId(e.target.value)}
                className="w-full px-3 py-2 rounded-lg border border-slate-300 bg-slate-50 text-xs font-bold text-slate-900 cursor-pointer"
              >
                {T_ACCOUNT_SCENARIOS.map((sc) => (
                  <option key={sc.id} value={sc.id}>
                    {sc.label}
                  </option>
                ))}
              </select>

              {/* Visual T-Account Split */}
              <div className="rounded-xl border-2 border-slate-800 overflow-hidden bg-white">
                <div className="bg-slate-900 text-white text-center py-1.5 text-xs font-bold font-mono tracking-wider">
                  GENERAL LEDGER DOUBLE-ENTRY POSTING (Dr = Cr)
                </div>
                <div className="grid grid-cols-2 divide-x-2 divide-slate-800 text-xs">
                  <div className="p-3 space-y-2 bg-emerald-50/40">
                    <div className="font-mono font-extrabold text-emerald-900 border-b border-slate-300 pb-1 flex justify-between">
                      <span>DR (DEBIT)</span>
                      <span>AMOUNT</span>
                    </div>
                    <div className="flex justify-between gap-2 font-semibold text-slate-900">
                      <span>{activeTx.drAccount}</span>
                      <span className="font-mono shrink-0">{fmtSaRand(activeTx.drAmount)}</span>
                    </div>
                  </div>
                  <div className="p-3 space-y-2 bg-blue-50/40">
                    <div className="font-mono font-extrabold text-blue-900 border-b border-slate-300 pb-1 flex justify-between">
                      <span>CR (CREDIT)</span>
                      <span>AMOUNT</span>
                    </div>
                    {activeTx.crAccounts.map((cr, idx) => (
                      <div key={idx} className="flex justify-between gap-2 font-semibold text-slate-900">
                        <span>{cr.name}</span>
                        <span className="font-mono shrink-0">{fmtSaRand(cr.amount)}</span>
                      </div>
                    ))}
                  </div>
                </div>
              </div>

              <div className="p-3 rounded-lg bg-amber-50 border border-amber-200 text-xs text-slate-800 leading-relaxed">
                <strong className="text-amber-950">Posting Rule:</strong> {activeTx.rule}
              </div>

              {/* DEAD CLIC Reference Matrix */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5 text-xs pt-1">
                <div className="p-3 rounded-lg bg-emerald-50/70 border border-emerald-200">
                  <div className="font-bold text-emerald-950 mb-1">DEAD — Debit Increases (+)</div>
                  <div className="text-slate-700">• <strong>E</strong>xpenses • <strong>A</strong>ssets • <strong>D</strong>rawings</div>
                </div>
                <div className="p-3 rounded-lg bg-blue-50/70 border border-blue-200">
                  <div className="font-bold text-blue-950 mb-1">CLIC — Credit Increases (+)</div>
                  <div className="text-slate-700">• <strong>L</strong>iabilities • <strong>I</strong>ncome • <strong>C</strong>apital</div>
                </div>
              </div>
            </div>
          </div>
        )}

        {activeTool === 'equation_ratios' && (
          <div className="space-y-3">
            <div className="bg-white p-4 rounded-xl border border-slate-200 shadow-2xs space-y-3">
              <div className="flex items-center justify-between gap-2 flex-wrap">
                <h3 className="text-xs font-bold text-slate-900 uppercase tracking-wider">
                  Accounting Equation: Assets = Owner&apos;s Equity + Liabilities
                </h3>
                {equationBalanced ? (
                  <span className="inline-flex items-center gap-1 text-[11px] font-bold text-emerald-800 bg-emerald-50 px-2.5 py-0.5 rounded-full border border-emerald-200">
                    <CheckCircle2 className="w-3.5 h-3.5" /> Balanced
                  </span>
                ) : (
                  <span className="inline-flex items-center gap-1 text-[11px] font-bold text-amber-800 bg-amber-50 px-2.5 py-0.5 rounded-full border border-amber-200">
                    <AlertCircle className="w-3.5 h-3.5" /> Imbalance: {fmtSaRand(Math.abs(assetVal - (equityVal + liabVal)))}
                  </span>
                )}
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
                <div className="p-2.5 bg-slate-50 rounded-lg border border-slate-200">
                  <div className="text-[11px] font-bold flex justify-between">
                    <span>Assets (A)</span>
                    <span className="font-mono text-emerald-700">{fmtSaRand(assetVal)}</span>
                  </div>
                  <input
                    type="range"
                    min="50000"
                    max="500000"
                    step="10000"
                    value={assetVal}
                    onChange={(e) => setAssetVal(Number(e.target.value))}
                    className="w-full accent-emerald-600 mt-1.5 cursor-pointer"
                  />
                </div>
                <div className="p-2.5 bg-slate-50 rounded-lg border border-slate-200">
                  <div className="text-[11px] font-bold flex justify-between">
                    <span>Owner&apos;s Equity (OE)</span>
                    <span className="font-mono text-blue-700">{fmtSaRand(equityVal)}</span>
                  </div>
                  <input
                    type="range"
                    min="10000"
                    max="400000"
                    step="10000"
                    value={equityVal}
                    onChange={(e) => setEquityVal(Number(e.target.value))}
                    className="w-full accent-blue-600 mt-1.5 cursor-pointer"
                  />
                </div>
                <div className="p-2.5 bg-slate-50 rounded-lg border border-slate-200">
                  <div className="text-[11px] font-bold flex justify-between">
                    <span>Liabilities (L)</span>
                    <span className="font-mono text-purple-700">{fmtSaRand(liabVal)}</span>
                  </div>
                  <input
                    type="range"
                    min="10000"
                    max="350000"
                    step="10000"
                    value={liabVal}
                    onChange={(e) => setLiabVal(Number(e.target.value))}
                    className="w-full accent-purple-600 mt-1.5 cursor-pointer"
                  />
                </div>
              </div>

              <button
                type="button"
                onClick={() => {
                  setEquityVal(Math.round(assetVal * 0.6));
                  setLiabVal(assetVal - Math.round(assetVal * 0.6));
                }}
                className="px-3 py-1 rounded-lg bg-slate-100 hover:bg-slate-200 border border-slate-300 text-xs font-semibold text-slate-700 cursor-pointer"
              >
                Rebalance OE + L to Match Assets
              </button>
            </div>

            {/* Liquidity Ratios Explorer */}
            <div className="bg-white p-4 rounded-xl border border-slate-200 shadow-2xs space-y-2.5">
              <div className="flex items-center justify-between">
                <h4 className="text-xs font-bold text-slate-900 uppercase tracking-wider">
                  Current Ratio vs. Acid-Test Ratio (Stock Deduction Effect)
                </h4>
                <span className="text-[11px] font-mono text-slate-600">
                  Stock = {inventorySharePct}% of Current Assets
                </span>
              </div>
              <input
                type="range"
                min="10"
                max="75"
                step="5"
                value={inventorySharePct}
                onChange={(e) => setInventorySharePct(Number(e.target.value))}
                className="w-full accent-[#13519C] cursor-pointer"
              />
              <div className="grid grid-cols-2 gap-2.5 text-xs">
                <div className="p-2.5 rounded-lg bg-blue-50 border border-blue-200">
                  <div className="text-[10px] font-bold text-blue-900 uppercase">Current Ratio (CA : CL)</div>
                  <div className="text-base font-mono font-extrabold text-blue-950">{currentRatio} : 1</div>
                  <div className="text-[10px] text-blue-700 font-mono">
                    {fmtSaRand(currentAssets)} ÷ {fmtSaRand(currentLiabilities)}
                  </div>
                </div>
                <div className="p-2.5 rounded-lg bg-amber-50 border border-amber-200">
                  <div className="text-[10px] font-bold text-amber-900 uppercase">Acid-Test ((CA − Stock) : CL)</div>
                  <div className="text-base font-mono font-extrabold text-amber-950">{acidTestRatio} : 1</div>
                  <div className="text-[10px] text-amber-800 font-mono">
                    Deducts slow-moving Trading Stock ({fmtSaRand(inventoryVal)})
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

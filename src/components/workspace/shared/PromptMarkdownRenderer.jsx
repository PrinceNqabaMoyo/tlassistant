import React from 'react';
import MathText from './mathx/MathText';

const ACRONYMS = new Set([
    'GAAP', 'VAT', 'CRJ', 'CPJ', 'DJ', 'CJ', 'CAJ', 'DAJ', 'PCJ', 'GJ',
    'DNA', 'RNA', 'ATP', 'UV', 'AC', 'DC', 'EMF', 'RMS', 'SI', 'NPK',
    'IFRS', 'SARS', 'BCEA', 'LRA', 'EEA', 'BBBEE', 'SWOT', 'PESTLE',
    'POPIA', 'NEMA', 'CITES', 'EIA', 'PH', 'CO2', 'H2O', 'SO2', 'NOX',
    '1D', '2D', '3D', 'SVG', 'HCF', 'LCM', 'BODMAS', 'SOHCAHTOA', 'VSEPR',
    'IUPAC', 'ICE', 'KC', 'SA', 'KZN', 'JSE', 'SARB', 'UIF', 'SETA', 'OHSA',
    'ROI', 'ROSHE', 'ROE', 'EPS', 'DPS', 'NAV', 'FIFO', 'UOM',
]);

/**
 * Converts an internal snake_case archetype/subskill ID (e.g. "01_gaap_historical_cost_principle")
 * into a clean, human-readable Title Case label for learner UI headers.
 */
export function formatHumanSubskill(rawSubskill) {
    if (!rawSubskill || typeof rawSubskill !== 'string') return '';
    const stripped = rawSubskill.trim().replace(/^\d+[_-]+/, '').replace(/_svg$/i, '');
    if (!stripped) return rawSubskill;
    const words = stripped.split(/[_\s-]+/).filter(Boolean);
    const formatted = words.map((w, idx) => {
        const up = w.toUpperCase();
        if (up === 'PH') return 'pH';
        if (up === 'KC') return 'Kc';
        if (ACRONYMS.has(up)) return up;
        const low = w.toLowerCase();
        if (idx > 0 && ['and', 'of', 'in', 'to', 'for', 'the', 'vs', 'with', 'from', 'on', 'at', 'by', 'or'].includes(low)) {
            return low === 'vs' ? 'vs.' : low;
        }
        return low.charAt(0).toUpperCase() + low.slice(1);
    });
    const joined = formatted.join(' ');
    return joined.length > 48 ? `${joined.slice(0, 45).trimEnd()}…` : joined;
}

/**
 * Renders inline text with KaTeX math protection and clean [M] / [A] / [CA] / [N marks] pill badges.
 */
export function formatTextWithMarkBadges(text) {
    if (!text || typeof text !== 'string') return text;
    const cleanedText = text
        .replace(/\bSS\[(M|A|CA)\]/g, '[$1]')
        .replace(/`(\[(?:(?:\d+\s*)?(?:M|A|CA)(?:\s*\+\s*(?:\d+\s*)?(?:M|A|CA))*|\d+\s*(?:marks?|mark)?)\])`/gi, '$1')
        .replace(/\s*\(r\d+_c\d+\)/gi, '')
        .replace(/\*\*([^*\n]*?(\$\$[\s\S]*?\$\$|\\\[[\s\S]*?\\\]|\$[^\$\n]+?\$|\\\([\s\S]*?\\\))[^*\n]*?)\*\*/g, '$1');

    const MATH_REGEX = /(\$\$[\s\S]*?\$\$|\\\[[\s\S]*?\\\]|\$[^\$\n]+?\$|\\\([\s\S]*?\\\))/g;
    const mathTokens = cleanedText.split(MATH_REGEX);

    return (
        <span>
            {mathTokens.map((segment, sIdx) => {
                if (segment.match(/^(\$\$|\\\[|\$|\\\()/)) {
                    return <MathText key={`m-${sIdx}`} text={segment} />;
                }
                const parts = segment.split(/(\[(?:(?:\d+\s*)?(?:M|A|CA)(?:\s*\+\s*(?:\d+\s*)?(?:M|A|CA))*|\d+\s*(?:marks?|mark)?)\])/g);
                return parts.map((part, pIdx) => {
                    if (part === '[M]' || /^\[(\d+)M\]$/.test(part)) {
                        return (
                            <span key={`${sIdx}-${pIdx}`} className="inline-flex items-center px-1.5 py-0.2 mx-1 rounded bg-indigo-100 text-indigo-800 text-[11px] font-mono font-bold border border-indigo-200">
                                {part} Method
                            </span>
                        );
                    }
                    if (part === '[A]' || /^\[(\d+)A\]$/.test(part)) {
                        return (
                            <span key={`${sIdx}-${pIdx}`} className="inline-flex items-center px-1.5 py-0.2 mx-1 rounded bg-emerald-100 text-emerald-800 text-[11px] font-mono font-bold border border-emerald-200">
                                {part} Accuracy
                            </span>
                        );
                    }
                    if (part === '[CA]' || /^\[(\d+)CA\]$/.test(part)) {
                        return (
                            <span key={`${sIdx}-${pIdx}`} className="inline-flex items-center px-1.5 py-0.2 mx-1 rounded bg-purple-100 text-purple-800 text-[11px] font-mono font-bold border border-purple-200">
                                {part} Consequential
                            </span>
                        );
                    }
                    if (/^\[(?:\d+\s*)?(?:M|A|CA)\s*\+\s*(?:\d+\s*)?(?:M|A|CA)\]$/i.test(part)) {
                        return (
                            <span key={`${sIdx}-${pIdx}`} className="inline-flex items-center px-1.5 py-0.2 mx-1 rounded bg-teal-100 text-teal-900 text-[11px] font-mono font-bold border border-teal-200">
                                {part}
                            </span>
                        );
                    }
                    const markNumMatch = part.match(/^\[(\d+)\s*(?:marks?|mark)?\]$/i);
                    if (markNumMatch) {
                        const mCount = markNumMatch[1];
                        return (
                            <span key={`${sIdx}-${pIdx}`} className="inline-flex items-center px-1.5 py-0.2 mx-1 rounded bg-blue-100 text-[#13519C] text-[11px] font-mono font-bold border border-blue-200">
                                [{mCount} mark{Number(mCount) > 1 ? 's' : ''}]
                            </span>
                        );
                    }
                    return <MathText key={`${sIdx}-${pIdx}`} text={part} />;
                });
            })}
        </span>
    );
}

/**
 * Renders multi-line prompt / memorandum text cleanly with:
 * - Markdown tables (right-aligned numeric/Rand cells in font-mono)
 * - Display & inline KaTeX blocks
 * - Section headings, numbered items, bullet lists, and mark badges
 */
export function renderFormattedPrompt(promptText) {
    if (!promptText || !promptText.trim()) {
        return (
            <p className="text-sm sm:text-base text-slate-500 italic font-sans">
                No question prompt loaded.
            </p>
        );
    }

    const cleanText = String(promptText)
        .replace(/\\r\\n/g, '\n')
        .replace(/\\n/g, '\n')
        .replace(/\\{3,}\s*/g, '\n\n');
    const lines = cleanText.split(/\r?\n/);
    const blocks = [];
    let currentTable = null;
    let currentMathBlock = null;

    for (let i = 0; i < lines.length; i++) {
        const rawLine = lines[i];
        const trimmed = rawLine.trim();

        if (currentMathBlock) {
            currentMathBlock.push(rawLine);
            if (trimmed.endsWith('\\]') || trimmed.endsWith('$$') || trimmed.includes('\\]') || (trimmed.startsWith('$$') && trimmed.length > 2)) {
                blocks.push({ type: 'math', raw: currentMathBlock.join('\n') });
                currentMathBlock = null;
            }
            continue;
        }

        if (
            (trimmed.startsWith('\\[') && !trimmed.endsWith('\\]')) ||
            (trimmed.startsWith('$$') && trimmed.slice(2).indexOf('$$') === -1)
        ) {
            if (currentTable) {
                blocks.push({ type: 'table', lines: currentTable });
                currentTable = null;
            }
            currentMathBlock = [rawLine];
            continue;
        }

        const isTableLine = trimmed.startsWith('|') && trimmed.endsWith('|') && trimmed.includes('|');
        const isSeparator = /^\|?(\s*:?-+:?\s*\|)+\s*:?-+:?\s*\|?$/.test(trimmed);

        if (isTableLine || (currentTable && isSeparator)) {
            if (!currentTable) currentTable = [];
            currentTable.push(trimmed);
        } else {
            if (currentTable) {
                blocks.push({ type: 'table', lines: currentTable });
                currentTable = null;
            }
            blocks.push({ type: 'text', raw: rawLine, trimmed });
        }
    }

    if (currentMathBlock) blocks.push({ type: 'math', raw: currentMathBlock.join('\n') });
    if (currentTable) blocks.push({ type: 'table', lines: currentTable });

    return (
        <div className="space-y-2.5 text-sm sm:text-base text-slate-800 leading-relaxed font-sans">
            {blocks.map((block, idx) => {
                if (block.type === 'table') {
                    const tableLines = block.lines;
                    if (tableLines.length === 0) return null;

                    const headerRaw = tableLines[0];
                    const headers = headerRaw
                        .split('|')
                        .map((c) => c.trim())
                        .filter((_, cIdx, arr) => cIdx > 0 && cIdx < arr.length - 1);

                    let dataStartIndex = 1;
                    const alignments = [];
                    if (tableLines.length > 1 && /^\|?(\s*:?-+:?\s*\|)+\s*:?-+:?\s*\|?$/.test(tableLines[1])) {
                        dataStartIndex = 2;
                        const sepCols = tableLines[1]
                            .split('|')
                            .map((c) => c.trim())
                            .filter((_, cIdx, arr) => cIdx > 0 && cIdx < arr.length - 1);

                        sepCols.forEach((col) => {
                            const left = col.startsWith(':');
                            const right = col.endsWith(':');
                            if (left && right) alignments.push('center');
                            else if (right) alignments.push('right');
                            else if (left) alignments.push('left');
                            else alignments.push('center');
                        });
                    }

                    const isTallyColumn = headers.map((h) => /\btall(?:y|ies)\b/i.test(String(h)));
                    const rows = [];
                    for (let r = dataStartIndex; r < tableLines.length; r++) {
                        const rowCols = tableLines[r]
                            .split('|')
                            .map((c) => c.trim())
                            .filter((_, cIdx, arr) => cIdx > 0 && cIdx < arr.length - 1);
                        if (rowCols.length > 0) rows.push(rowCols);
                    }

                    return (
                        <div key={idx} className="my-3 overflow-x-auto rounded-xl border border-slate-200 bg-white shadow-2xs">
                            <table className="min-w-full divide-y divide-slate-200 text-xs sm:text-sm font-sans">
                                {headers.length > 0 && (
                                    <thead className="bg-slate-50 text-slate-700 font-bold uppercase tracking-wider text-[11px]">
                                        <tr>
                                            {headers.map((h, hIdx) => {
                                                const align = alignments[hIdx] || 'center';
                                                return (
                                                    <th
                                                        key={hIdx}
                                                        className={`px-3.5 py-2.5 ${
                                                            align === 'right'
                                                                ? 'text-right'
                                                                : align === 'left'
                                                                    ? 'text-left'
                                                                    : 'text-center'
                                                        }`}
                                                    >
                                                        <MathText text={h} />
                                                    </th>
                                                );
                                            })}
                                        </tr>
                                    </thead>
                                )}
                                <tbody className="divide-y divide-slate-100 bg-white">
                                    {rows.map((row, rIdx) => (
                                        <tr key={rIdx} className="odd:bg-white even:bg-slate-50/60 hover:bg-blue-50/40 transition-colors">
                                            {row.map((cell, cIdx) => {
                                                const align = alignments[cIdx] || 'center';
                                                const trimmedCell = String(cell || '').trim();
                                                const isRandOrNum = /^R\s?[\d\s,.-]+$|^\(?[\d\s,]+(?:\.\d+)?%?\)?$/.test(trimmedCell);
                                                const tallyMatch = isTallyColumn[cIdx] ? trimmedCell.match(/^(\d+)(?:\s*marks?)?$/i) : null;
                                                const isTallyDigit = Boolean(tallyMatch);
                                                return (
                                                    <td
                                                        key={cIdx}
                                                        className={`px-3.5 py-2 text-slate-800 ${
                                                            align === 'right'
                                                                ? 'text-right font-mono font-medium'
                                                                : align === 'left'
                                                                    ? `text-left ${isRandOrNum ? 'font-mono font-medium' : ''}`
                                                                    : 'text-center font-mono'
                                                        }`}
                                                    >
                                                        <MathText text={isTallyDigit ? `[TALLY:${tallyMatch[1]}]` : cell} />
                                                    </td>
                                                );
                                            })}
                                        </tr>
                                    ))}
                                </tbody>
                            </table>
                        </div>
                    );
                }

                if (block.type === 'math') {
                    return (
                        <div key={idx} className="my-3 overflow-x-auto text-center py-1">
                            <MathText text={block.raw} />
                        </div>
                    );
                }

                const line = block.trimmed;
                if (!line) return <div key={idx} className="h-1.5" />;

                if (/^---+$/.test(line)) {
                    return <hr key={idx} className="my-2 border-t border-slate-200/80" />;
                }

                const isHeading =
                    /^(?:#+\s*)?(?:\*\*)?(required|information|transactions|balances|instructions|note|statement|details|part\s+\d+[^:]*):?(?:\*\*)?$/i.test(line) ||
                    (/^(\*\*|#+\s*)?[A-Z][A-Za-z0-9\s—\-&()]+:?(\*\*)?$/.test(line) && line.length < 65);

                if (isHeading) {
                    return (
                        <div key={idx} className="pt-2 pb-0.5 border-b border-slate-200">
                            <h5 className="font-bold text-slate-900 text-xs uppercase tracking-wider font-sans">
                                {line.replace(/\*\*/g, '').replace(/^#+\s*/, '')}
                            </h5>
                        </div>
                    );
                }

                const numberedMatch = line.match(/^(\d+[.)]|\bDay\s+\d+:?)\s+(.*)$/i);
                if (numberedMatch) {
                    const [, numPrefix, content] = numberedMatch;
                    return (
                        <div key={idx} className="flex items-start gap-2.5 my-1 pl-1">
                            <span className="shrink-0 px-2 py-0.5 rounded-md bg-slate-100 text-slate-700 text-xs font-mono font-bold border border-slate-200 mt-0.5 shadow-2xs">
                                {numPrefix}
                            </span>
                            <div className="text-slate-800 text-sm sm:text-base leading-relaxed flex-1">
                                {formatTextWithMarkBadges(content)}
                            </div>
                        </div>
                    );
                }

                const bulletMatch = line.match(/^([-•*])\s+(.*)$/);
                if (bulletMatch) {
                    const [, , content] = bulletMatch;
                    return (
                        <div key={idx} className="flex items-start gap-2.5 my-1 pl-2">
                            <span className="shrink-0 text-[#13519C] font-bold text-base leading-none mt-0.5">•</span>
                            <div className="text-slate-800 text-sm sm:text-base leading-relaxed flex-1">
                                {formatTextWithMarkBadges(content)}
                            </div>
                        </div>
                    );
                }

                return (
                    <p key={idx} className="text-slate-800 text-sm sm:text-base leading-relaxed">
                        {formatTextWithMarkBadges(line)}
                    </p>
                );
            })}
        </div>
    );
}

/**
 * Extracts structured full memorandum markdown across all 6-pillar backend generator schemas.
 */
export function extractMemorandumContent(question) {
    if (!question) return '';
    const sections = [];

    const mcqOpts = Array.isArray(question.options_latex) && question.options_latex.length > 0
        ? question.options_latex
        : (Array.isArray(question.options) && question.options.length > 0 ? question.options : null);

    if (mcqOpts) {
        let optIdx = -1;
        const parsedIdx = parseInt(question.correct_index, 10);
        if (!isNaN(parsedIdx) && parsedIdx >= 0 && parsedIdx < mcqOpts.length) {
            optIdx = parsedIdx;
        } else {
            const targetAns = question.correct_answer ?? question.sample_answer ?? question.ideal_answer;
            if (targetAns !== undefined && targetAns !== null) {
                const caStr = String(targetAns).trim();
                optIdx = mcqOpts.findIndex((o) => String(o).trim() === caStr || String(o).trim().startsWith(`${caStr}.`) || String(o).trim().startsWith(`${caStr})`));
                if (optIdx === -1 && /^[A-D]$/i.test(caStr)) {
                    optIdx = caStr.toUpperCase().charCodeAt(0) - 65;
                }
            }
        }
        if (optIdx >= 0 && optIdx < mcqOpts.length) {
            const letter = String.fromCharCode(65 + optIdx);
            const rawOptText = String(mcqOpts[optIdx]).replace(/^[A-D][.)]\s*/i, '').trim();
            sections.push(`**Correct Answer:** **${letter}.** ${rawOptText} [A]`);
        } else if (question.correct_answer || question.sample_answer || question.ideal_answer) {
            const fallbackAns = question.correct_answer || question.sample_answer || question.ideal_answer;
            sections.push(`**Correct Answer:** ${fallbackAns} [A]`);
        }
    }

    const rawWorkedPrimary = (
        (typeof question.worked_solution === 'string' && question.worked_solution.trim() && question.worked_solution) ||
        (typeof question.solution === 'string' && question.solution.trim() && question.solution) ||
        (typeof question.model_answer === 'string' && question.model_answer.trim() && question.model_answer) ||
        (typeof question.ideal_answer === 'string' && question.ideal_answer.trim() && question.ideal_answer) ||
        (typeof question.memo === 'string' && question.memo.trim() && question.memo) ||
        (typeof question.explanation === 'string' && question.explanation.trim() && question.explanation) ||
        ''
    );
    const workedAlreadyHasSteps = /step-by-step|worked\s+calculations|working\s*&\s*formulas/i.test(rawWorkedPrimary);

    if (question.canonical_solution && typeof question.canonical_solution === 'object' && !workedAlreadyHasSteps) {
        const cs = question.canonical_solution;
        const steps = [];
        if (Array.isArray(cs.steps) && cs.steps.length > 0) {
            steps.push('**Step-by-Step Procedure:**');
            cs.steps.forEach((st, idx) => {
                const body = st.justification || st.explanation || st.to_latex || st.latex || st.step || '';
                const hasMathTokens = /\\|\^|_/.test(String(body)) && !String(body).includes('$') && !String(body).includes(' ');
                const formattedBody = hasMathTokens ? `$${body}$` : String(body);
                const opDesc = st.op ? ` *(${st.op})*` : '';
                const alreadyTagged = /\[(?:\d+\s*)?(?:M|A|CA)(?:\s*\+\s*(?:\d+\s*)?(?:M|A|CA))*\]/i.test(formattedBody);
                const markTag = alreadyTagged
                    ? ''
                    : (st.mark_type ? ` [${st.mark_type}]` : (idx === cs.steps.length - 1 ? ' [A]' : ' [M]'));
                steps.push(`${idx + 1}. ${formattedBody}${opDesc}${markTag}`);
            });
        }
        if (cs.final_latex) {
            steps.push(`**Final Evaluated Answer:** $${cs.final_latex}$ [A]`);
        }
        if (steps.length > 0) sections.push(steps.join('\n\n'));
    } else if (Array.isArray(question.steps) && question.steps.length > 0 && !workedAlreadyHasSteps) {
        const formattedSteps = question.steps.map((s, idx) => {
            if (typeof s === 'string') return `${idx + 1}. ${s}`;
            return `${idx + 1}. ${s.explanation || s.justification || s.step || s.rule || JSON.stringify(s)}`;
        }).join('\n\n');
        sections.push(formattedSteps);
    }

    const subPartsList = Array.isArray(question.sub_questions) ? question.sub_questions : (Array.isArray(question.parts) ? question.parts : null);
    if (subPartsList && subPartsList.length > 0) {
        const formattedParts = subPartsList.map((p, idx) => {
            const partLabel = p.part || p.id || String.fromCharCode(97 + idx);
            const ans = p.answer || p.correct_answer || p.expected_answer || p.sample_answer || '';
            const marks = p.marks ? ` [${p.marks} mark${p.marks > 1 ? 's' : ''}]` : '';
            const working = p.working || p.explanation || p.solution || p.steps || '';
            let partBlock = `**(${partLabel})** ${ans ? `**Answer:** ${ans}${marks}` : ''}`;
            if (working) {
                partBlock += `\n\n*Working / Explanation:*\n${typeof working === 'object' ? JSON.stringify(working) : working}`;
            }
            return partBlock;
        });
        sections.push(formattedParts.join('\n\n---\n\n'));
    }

    const primarySolution = (
        (typeof question.worked_solution === 'string' && question.worked_solution.trim() && question.worked_solution) ||
        (typeof question.solution === 'string' && question.solution.trim() && question.solution) ||
        (typeof question.model_answer === 'string' && question.model_answer.trim() && question.model_answer) ||
        (typeof question.ideal_answer === 'string' && question.ideal_answer.trim() && question.ideal_answer) ||
        (typeof question.memo === 'string' && question.memo.trim() && question.memo) ||
        (typeof question.explanation === 'string' && question.explanation.trim() && question.explanation) ||
        (typeof question.sample_answer === 'string' && question.sample_answer.trim() && `**Model Answer:** ${question.sample_answer}`) ||
        (!mcqOpts && question.correct_answer ? `**Expected Answer:** ${question.correct_answer}` : '') ||
        (!mcqOpts && question.expected_answer !== undefined && question.expected_answer !== null ? `**Expected Answer:** ${typeof question.expected_answer === 'object' ? JSON.stringify(question.expected_answer) : question.expected_answer}` : '')
    );
    if (primarySolution && !sections.includes(primarySolution)) {
        sections.push(primarySolution);
    }

    const workedHasCompleteLedgerMemo = workedAlreadyHasSteps && /\|\s*:?-{3,}:?\s*\|/.test(rawWorkedPrimary);

    if (!mcqOpts && !question.canonical_solution?.final_latex && !workedHasCompleteLedgerMemo) {
        const explicitFinal = question.answer_latex || question.correct_answer || question.expected_answer || question.sample_answer;
        if (explicitFinal && typeof explicitFinal !== 'object') {
            const finalStr = String(explicitFinal).trim();
            const joinedSoFar = sections.join('\n');
            if (finalStr && !joinedSoFar.includes(finalStr)) {
                sections.push(`**Final Answer:** ${finalStr} [A]`);
            }
        }
    }

    const markingPoints = (
        (Array.isArray(question.marking_schema?.marking_points) && question.marking_schema.marking_points) ||
        (Array.isArray(question.marking_points) && question.marking_points) ||
        null
    );
    if (markingPoints && markingPoints.length > 0 && !workedHasCompleteLedgerMemo) {
        const schemaLines = ['**Official Marking Points Allocation:**'];
        markingPoints.forEach((mp, idx) => {
            if (typeof mp === 'string') {
                schemaLines.push(`• Point ${idx + 1}: ${mp}`);
            } else {
                const desc = mp.desc || mp.point || mp.name || '';
                const marks = mp.marks || 1;
                schemaLines.push(`• Point ${idx + 1} [${marks} mark${marks > 1 ? 's' : ''}]: ${desc}`);
            }
        });
        sections.push(schemaLines.join('\n'));
    } else if (Array.isArray(question.content_rubric) && question.content_rubric.length > 0) {
        const rubricLines = ['**Official Content Rubric Criteria:**'];
        question.content_rubric.forEach((cr, idx) => {
            const criterion = cr.criterion || `Criterion ${idx + 1}`;
            const maxMarks = cr.max_marks || 2;
            const concepts = Array.isArray(cr.key_concepts) ? ` *(Target concepts: ${cr.key_concepts.join(', ')})*` : '';
            rubricLines.push(`• ${criterion} [${maxMarks} mark${maxMarks > 1 ? 's' : ''}]${concepts}`);
        });
        sections.push(rubricLines.join('\n'));
    }

    if (Array.isArray(question.guidelines) && question.guidelines.length > 0) {
        sections.push('**Marking Guidelines:**\n' + question.guidelines.join('\n'));
    }

    // Reconstruct a 4-layer Ledger / Tabular Memorandum if no rich worked_solution was provided
    const journalObj = (question.journal && typeof question.journal === 'object' && question.journal) || null;
    const tableSchemaObj = (question.table_schema && typeof question.table_schema === 'object' && question.table_schema) || null;
    const ledgerHeaders = question.headers || journalObj?.headers || tableSchemaObj?.headers || [];
    const ledgerRows = question.rows || journalObj?.rows || tableSchemaObj?.rows || [];
    const ledgerMap = question.correct_map || journalObj?.correct_map || {};
    const joinedCheck = sections.join('\n');

    const hasExistingTable = /\|\s*:?-{3,}:?\s*\|/.test(joinedCheck);

    if (Array.isArray(ledgerRows) && ledgerRows.length > 0 && !hasExistingTable) {
        const colCount = Math.max(
            Array.isArray(ledgerHeaders) ? ledgerHeaders.length : 0,
            ...ledgerRows.map((r) => (Array.isArray(r) ? r.length : 0))
        );
        if (colCount > 0) {
            const hdrs = Array.from({ length: colCount }, (_, i) =>
                String(ledgerHeaders[i] ?? `Col ${i + 1}`).replace(/\|/g, '/').trim()
            );
            const mdLines = [
                `| ${hdrs.join(' | ')} |`,
                `| ${hdrs.map(() => '---').join(' | ')} |`,
            ];
            ledgerRows.forEach((row, rIdx) => {
                if (!Array.isArray(row)) return;
                const cells = Array.from({ length: colCount }, (_, cIdx) => {
                    const cell = row[cIdx];
                    if (cell && typeof cell === 'object') {
                        const cid = cell.cell_id || cell.coordinate || `r${rIdx}_c${cIdx}`;
                        const exp = ledgerMap[cid] ?? ledgerMap[`r${rIdx}_c${cIdx}`] ?? cell.expected ?? cell.value ?? '';
                        const isReq = Boolean(cell.editable || cell.type === 'required' || ledgerMap[cid] !== undefined);
                        const clean = String(exp).replace(/\|/g, '/').trim();
                        return isReq && clean ? `**${clean}** ✓` : clean;
                    }
                    return String(cell ?? '').replace(/\|/g, '/').trim();
                });
                mdLines.push(`| ${cells.join(' | ')} |`);
            });

            const ruleHint = [question.hints?.tier_1 || question.hints?.tier1, question.hints?.tier_2 || question.hints?.tier2]
                .filter(Boolean)
                .join(' ');
            const calcStep = question.hints?.tier_3 || question.hints?.tier3 || '';
            const ledgerMemoParts = [];
            if (ruleHint) ledgerMemoParts.push(`**Accounting Principle & Double-Entry Rule:**\n${ruleHint}`);
            if (calcStep) ledgerMemoParts.push(`**Step-by-Step Calculation:**\n${calcStep}`);
            ledgerMemoParts.push(`**Completed Official Marking Table:**\n\n${mdLines.join('\n')}`);
            sections.push(ledgerMemoParts.join('\n\n'));
        }
    }

    const rawOut = sections.length > 0 ? sections.join('\n\n---\n\n') : 'Complete standard marking steps.';
    return rawOut.replace(/(#+\s*Memorandum\s*&\s*Worked\s*Solution\s*\n+){2,}/gi, '### Memorandum & Worked Solution\n\n');
}

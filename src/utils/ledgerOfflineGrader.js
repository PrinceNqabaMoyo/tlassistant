/**
 * Deterministic Offline / Fallback Grader for 2D Accounting & EMS Ledger Questions.
 * Mirrors caps-ai-backend/app/services/evaluation_service.py (_clean_number_str + _grade_ledger)
 * so South African comma decimals ('11 500,00', 'R11 500,00'), dot decimals ('11500.00'),
 * and integers ('11500') evaluate identically online and offline.
 */

export function cleanAccountingNumberStr(raw) {
  if (raw === null || raw === undefined) return '';
  let s = String(raw).trim();
  if (!s) return '';

  // Strip currency prefix (R, $, €, £)
  s = s.replace(/^[Rr$€£]\s*/, '');

  // Accounting bracketed negative: '(1 500,00)' -> '-1 500,00'
  if (/^\(\s*\d[\d\s,.]*\)$/.test(s)) {
    s = '-' + s.slice(1, -1).trim();
  }

  // Distinguish South African decimal comma ('11 500,00', '11.500,00', '12,5') vs thousand comma ('11,500.00')
  if (s.includes(',') && s.includes('.')) {
    if (s.lastIndexOf(',') > s.lastIndexOf('.')) {
      s = s.replace(/\./g, '').replace(',', '.');
    } else {
      s = s.replace(/,/g, '');
    }
  } else if (s.includes(',')) {
    if (/,\d{1,2}$/.test(s)) {
      s = s.replace(/\s+/g, '').replace(',', '.');
    } else {
      s = s.replace(/[,\s]+(?=\d{3}(?:\b|\D))/g, '');
    }
  }

  s = s.replace(/\s+/g, '');
  return s;
}

export function parseAccountingNumber(raw) {
  if (typeof raw === 'number') return Number.isFinite(raw) ? raw : null;
  const cleaned = cleanAccountingNumberStr(raw);
  if (!cleaned) return null;
  const num = Number(cleaned);
  return Number.isFinite(num) ? num : null;
}

function normalizeTextCell(raw) {
  return String(raw || '')
    .trim()
    .toLowerCase()
    .replace(/\s+/g, ' ');
}

export function gradeLedgerOffline(question, userAnswer) {
  const journal = (question && typeof question.journal === 'object' && question.journal) || {};
  const tableSchema = (question && typeof question.table_schema === 'object' && question.table_schema) || {};

  let correctMap = { ...(journal.correct_map || {}), ...(question?.correct_map || {}) };
  const rows = question?.rows || journal.rows || tableSchema.rows || [];

  if (Object.keys(correctMap).length === 0 && Array.isArray(rows)) {
    rows.forEach((r, rIdx) => {
      if (!Array.isArray(r)) return;
      r.forEach((c, cIdx) => {
        if (c && typeof c === 'object') {
          const cid = c.cell_id || c.coordinate || `r${rIdx}_c${cIdx}`;
          const exp = c.expected ?? c.solution ?? (c.type === 'required' ? c.value : null);
          if (exp !== null && exp !== undefined && String(exp).trim() !== '') {
            correctMap[String(cid)] = exp;
          }
        }
      });
    });
  }

  const cellMarksMap = { ...(journal.cell_marks || {}), ...(question?.cell_marks || {}) };
  const hasExplicitCellMarks = Object.keys(cellMarksMap).length > 0;

  let submittedCells = {};
  if (userAnswer && typeof userAnswer === 'object') {
    if (userAnswer.cells && typeof userAnswer.cells === 'object') {
      submittedCells = { ...userAnswer.cells };
    }
    Object.entries(userAnswer).forEach(([k, v]) => {
      if (k !== 'cells' && typeof v !== 'object') {
        submittedCells[k] = v;
      }
    });
  }

  const cellResults = {};
  const markingBreakdown = [];
  let earnedRaw = 0;
  let maxRaw = 0;

  Object.entries(correctMap).forEach(([cellId, expectedRaw]) => {
    const expStr = String(expectedRaw ?? '').trim();
    if (!expStr) return;

    const weight = hasExplicitCellMarks ? Number(cellMarksMap[cellId] || 1) : 1;
    const studentRaw =
      submittedCells[cellId] ??
      submittedCells[cellId.replace(/^t0_/, '')] ??
      submittedCells[`t0_${cellId}`] ??
      '';

    const expNum = parseAccountingNumber(expStr);
    let cellCorrect = false;
    if (expNum !== null) {
      const stuNum = parseAccountingNumber(studentRaw);
      cellCorrect = stuNum !== null && Math.abs(stuNum - expNum) <= 0.02;
    } else {
      cellCorrect = normalizeTextCell(studentRaw) === normalizeTextCell(expStr);
    }

    const cellScore = cellCorrect ? weight : 0;
    earnedRaw += cellScore;
    maxRaw += weight;

    cellResults[cellId] = {
      score: cellScore,
      max_score: weight,
      is_correct: cellCorrect,
      feedback: cellCorrect ? 'Correct.' : `Incorrect. Expected ${expStr}`,
    };

    markingBreakdown.push({
      id: cellId,
      label: `Cell ${cellId}`,
      earned_marks: cellScore,
      max_marks: weight,
      mark_type: weight >= 2 ? 'M+A' : 'A',
      status: cellCorrect ? 'full' : 'missed',
      feedback: cellCorrect ? `Verified (${expStr})` : `Expected ${expStr}`,
    });
  });

  const declaredMarks = Number(question?.marks || maxRaw || 1);
  const finalMax = hasExplicitCellMarks ? maxRaw : (maxRaw === 1 && declaredMarks > 3 ? 1 : declaredMarks);
  const finalScore =
    maxRaw <= 0
      ? 0
      : hasExplicitCellMarks || finalMax === maxRaw
      ? earnedRaw
      : Math.round(((earnedRaw / maxRaw) * finalMax) * 10) / 10;

  const isCorrect = finalMax > 0 && finalScore >= finalMax * 0.8;

  return {
    score: finalScore,
    maxScore: finalMax,
    isCorrect,
    cellResults,
    markingBreakdown,
    feedback: `Scored ${finalScore} out of ${finalMax}.`,
  };
}

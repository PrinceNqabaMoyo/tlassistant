import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { chromium } from 'playwright';

const DIST_DIR = path.resolve('dist');
const ARTIFACT_DIR = 'C:/Users/princ/.gemini/antigravity/brain/1d15265b-8900-4d95-a91c-abc8a7730424';

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.woff2': 'font/woff2',
  '.woff': 'font/woff',
  '.ttf': 'font/ttf',
};

function startStaticServer() {
  return new Promise((resolve) => {
    const server = http.createServer((req, res) => {
      const reqPath = (req.url || '/').split('?')[0];
      let filePath = path.join(DIST_DIR, reqPath === '/' ? 'index.html' : reqPath);
      if (!fs.existsSync(filePath) || fs.statSync(filePath).isDirectory()) {
        filePath = path.join(DIST_DIR, 'index.html');
      }
      const ext = path.extname(filePath).toLowerCase();
      res.writeHead(200, { 'Content-Type': MIME[ext] || 'application/octet-stream' });
      fs.createReadStream(filePath).pipe(res);
    });
    server.listen(0, '127.0.0.1', () => {
      const addr = server.address();
      resolve({ server, url: `http://127.0.0.1:${addr.port}` });
    });
  });
}

const SAMPLE_ACCOUNTING_Q = {
  id: 'acc_gr11_gp_101',
  subskill: '01_income_statement_gross_profit_calculation',
  modality: 'math',
  question_type: 'short_answer',
  marks: 3,
  prompt: [
    'The following data relates to **Ubuntu Traders** for the financial year ended **28 February 2026**:',
    '',
    '| Account Item | Amount (R) |',
    '| :--- | ---: |',
    '| Sales | R 850 000 |',
    '| Cost of Sales | R 520 000 |',
    '| Operating Expenses | R 180 000 |',
    '',
    'Calculate the **Gross Profit** (in Rands) for the financial year.',
  ].join('\n'),
  correct_answer: '330 000',
  expected_answer: 'R 330 000',
  worked_solution: [
    '**Step 1 [1M]:** State the Gross Profit formula: $\\text{Gross Profit} = \\text{Sales} - \\text{Cost of Sales}$.',
    '**Step 2 [1M]:** Substitute the given values: $850\\ 000 - 520\\ 000$ (exclude Operating Expenses).',
    '**Step 3 [1A]:** $\\text{Gross Profit} = \\text{R } 330\\ 000$.',
  ].join('\n'),
  hints: {
    tier_1: 'Focus only on the trading section items (Sales and Cost of Sales), not operating expenses.',
    tier_2: 'Gross Profit = Sales − Cost of Sales. Operating expenses are deducted later to find Operating Profit.',
    tier_3: 'Subtract R 520 000 from R 850 000 to determine Gross Profit in Rands.',
  },
  marking_schema: {
    total_marks: 3,
    marking_points: [
      { id: 'mp1', desc: 'Correct formula: Gross Profit = Sales − Cost of Sales', marks: 1, mark_type: 'M' },
      { id: 'mp2', desc: 'Accurate substitution excluding Operating Expenses (850 000 − 520 000)', marks: 1, mark_type: 'M' },
      { id: 'mp3', desc: 'Final accuracy mark: R 330 000', marks: 1, mark_type: 'A' },
    ],
  },
};

(async () => {
  const { server, url } = await startStaticServer();
  const consoleErrors = [];
  const browser = await chromium.launch({
    headless: true,
    args: ['--no-sandbox', '--disable-setuid-sandbox', '--disable-gpu'],
  });

  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    page.on('console', (msg) => {
      if (msg.type() === 'error') consoleErrors.push(msg.text());
    });
    page.on('pageerror', (err) => consoleErrors.push(err.message));

    // Open UniversalWorkspace Harness served from production dist/
    await page.goto(`${url}/?harness=universal_workspace`, { waitUntil: 'domcontentloaded', timeout: 60000 });
    await page.waitForSelector('[data-testid="universal-workspace-harness-ready"]', { timeout: 60000 });

    // ── FLOW A: Paper-Light Studio + Diagnostic Strict Hint Lock + Humanized Subskill ──
    await page.evaluate((q) => {
      window.__SET_WORKSPACE_QUESTION__(q, {
        grade: '11',
        subject: 'Accounting',
        topic: 'Income Statements',
        mode: 'diagnostic',
      });
    }, SAMPLE_ACCOUNTING_Q);

    const surface = page.locator('[data-testid="question-surface"]');
    await surface.waitFor({ state: 'visible', timeout: 15000 });

    const canvasReg = await surface.getAttribute('data-canvas-register');
    if (canvasReg !== 'paper_light_studio') {
      throw new Error(`FAIL Flow A: Expected paper_light_studio, got ${canvasReg}`);
    }
    const hintBtnCount = await page.locator('[data-testid="btn-toggle-hints"]').count();
    if (hintBtnCount !== 0) {
      throw new Error(`FAIL Flow A: Hints toggle must be locked/hidden in Diagnostic mode, found ${hintBtnCount}`);
    }
    const subBadge = await page.locator('[data-testid="badge-subskill-header"]').innerText();
    if (subBadge.includes('_')) {
      throw new Error(`FAIL Flow A: Raw snake_case subskill leaked into header: ${subBadge}`);
    }
    await page.screenshot({ path: `${ARTIFACT_DIR}/ui_01_studio_diagnostic.png`, fullPage: false });
    console.log(`[PASS Flow A] Paper-Light Studio | Diagnostic hints locked | Humanized subskill="${subBadge}"`);

    // ── FLOW B: Full Marks (100%) Verdict + Side-by-Side Comparison + Optional Memo ──
    await page.evaluate((q) => {
      window.__SET_WORKSPACE_QUESTION__(q, {
        grade: '11',
        subject: 'Accounting',
        topic: 'Income Statements',
        mode: 'scaffold',
      });
    }, SAMPLE_ACCOUNTING_Q);

    const input = page.locator('[data-testid="input-math-answer"], input[type="text"], textarea').first();
    await input.waitFor({ state: 'visible', timeout: 15000 });
    await input.fill('330 000');
    await page.locator('[data-testid="btn-check-answer"]').click();

    const banner = page.locator('[data-testid="banner-marks-awarded"]');
    await banner.waitFor({ state: 'visible', timeout: 15000 });
    const fullState = await banner.getAttribute('data-verdict-state');
    if (fullState !== 'full') {
      throw new Error(`FAIL Flow B: Expected verdict state "full", got "${fullState}"`);
    }
    await page.locator('[data-testid="verdict-answer-comparison"]').waitFor({ state: 'visible', timeout: 5000 });
    const memoOpenCount = await page.locator('[data-testid="panel-full-memo"]').count();
    if (memoOpenCount !== 0) {
      throw new Error('FAIL Flow B: Memo should remain compact behind [View Memo] on 100% full marks.');
    }
    await banner.scrollIntoViewIfNeeded();
    await page.waitForTimeout(250);
    await page.screenshot({ path: `${ARTIFACT_DIR}/ui_02_verdict_full_marks.png`, fullPage: false });

    // Open Memo & Key Takeaway
    await page.locator('[data-testid="btn-view-full-memo"]').click();
    await page.locator('[data-testid="panel-full-memo"]').waitFor({ state: 'visible', timeout: 5000 });
    await page.locator('[data-testid="memo-key-takeaway"]').waitFor({ state: 'visible', timeout: 5000 });
    await page.locator('[data-testid="panel-full-memo"]').scrollIntoViewIfNeeded();
    await page.waitForTimeout(250);
    await page.screenshot({ path: `${ARTIFACT_DIR}/ui_03_memo_and_takeaway.png`, fullPage: false });
    console.log('[PASS Flow B] Full-marks emerald verdict + side-by-side comparison + Memo/Key Takeaway card.');

    // ── FLOW C: Missed Answer (0/3) -> Rose Verdict + Auto-Expanded Memo & SimuLearn ──
    await page.evaluate((q) => {
      window.__SET_WORKSPACE_QUESTION__(q, {
        grade: '11',
        subject: 'Accounting',
        topic: 'Income Statements',
        mode: 'scaffold',
      });
    }, SAMPLE_ACCOUNTING_Q);

    await input.waitFor({ state: 'visible', timeout: 10000 });
    await input.fill('150 000');
    await page.locator('[data-testid="btn-check-answer"]').click();

    await banner.waitFor({ state: 'visible', timeout: 15000 });
    const missedState = await banner.getAttribute('data-verdict-state');
    if (missedState !== 'missed') {
      throw new Error(`FAIL Flow C: Expected verdict state "missed", got "${missedState}"`);
    }
    await page.locator('[data-testid="panel-full-memo"]').waitFor({ state: 'visible', timeout: 5000 });
    await page.locator('[data-testid="btn-verdict-simulearn"]').waitFor({ state: 'visible', timeout: 5000 });
    await page.screenshot({ path: `${ARTIFACT_DIR}/ui_04_verdict_missed_auto_memo.png`, fullPage: true });
    console.log('[PASS Flow C] Missed-marks rose verdict + auto-expanded Memo + Key Takeaway + SimuLearn CTA.');

    // Verify Partial Marks (2/3) Amber State + [M]/[A] Breakdown
    await page.evaluate(() => {
      window.__SET_WORKSPACE_RESULT__({
        score: 2,
        total: 3,
        earned_marks: 2,
        max_marks: 3,
        is_correct: false,
        feedback: 'Method marks awarded; check final subtraction.',
        marking_breakdown: [
          { id: 'mp1', mark_type: 'M', label: 'Gross Profit = Sales − Cost of Sales', earned_marks: 1, max_marks: 1, status: 'full' },
          { id: 'mp2', mark_type: 'M', label: 'Substituted 850 000 − 520 000', earned_marks: 1, max_marks: 1, status: 'full' },
          { id: 'mp3', mark_type: 'A', label: 'Final value R 330 000', earned_marks: 0, max_marks: 1, status: 'missed' },
        ],
      });
    });
    const partialState = await banner.getAttribute('data-verdict-state');
    if (partialState !== 'partial') {
      throw new Error(`FAIL Flow C2: Expected verdict state "partial", got "${partialState}"`);
    }
    await page.locator('[data-testid="marking-breakdown-panel"]').waitFor({ state: 'visible', timeout: 5000 });
    console.log('[PASS Flow C2] Partial-marks amber verdict + [M]/[A] breakdown panel.');

    // ── FLOW D: Formal Exam-Paper Register (Stage 3 Assessment) ──
    await page.evaluate((q) => {
      window.__SET_WORKSPACE_QUESTION__(q, {
        grade: '11',
        subject: 'Accounting',
        topic: 'Income Statements',
        mode: 'assessment',
      });
    }, SAMPLE_ACCOUNTING_Q);

    await page.locator('[data-testid="exam-paper-register-header"]').waitFor({ state: 'visible', timeout: 10000 });
    await page.locator('[data-testid="exam-timer-display"]').waitFor({ state: 'visible', timeout: 5000 });
    const examReg = await surface.getAttribute('data-canvas-register');
    if (examReg !== 'exam_paper') {
      throw new Error(`FAIL Flow D: Expected exam_paper register, got ${examReg}`);
    }
    const examHints = await page.locator('[data-testid="btn-toggle-hints"]').count();
    if (examHints !== 0) {
      throw new Error(`FAIL Flow D: Hints must be hidden in Exam mode, found ${examHints}`);
    }
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.waitForTimeout(300);
    await page.screenshot({ path: `${ARTIFACT_DIR}/ui_05_exam_paper_register.png`, fullPage: false });
    console.log('[PASS Flow D] Formal Exam-Paper Register header, countdown timer, and zero hints.');

    // ── FLOW E: Mobile (390x844) Clean Stacking & Zero Horizontal Overflow ──
    await page.setViewportSize({ width: 390, height: 844 });
    await page.evaluate((q) => {
      window.__SET_WORKSPACE_QUESTION__(q, {
        grade: '11',
        subject: 'Accounting',
        topic: 'Income Statements',
        mode: 'scaffold',
      });
    }, SAMPLE_ACCOUNTING_Q);
    await page.waitForTimeout(300);
    const overflowPx = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
    if (overflowPx > 2) {
      throw new Error(`FAIL Flow E: Mobile horizontal overflow detected (${overflowPx}px).`);
    }
    await page.screenshot({ path: `${ARTIFACT_DIR}/ui_06_mobile_workspace.png`, fullPage: false });
    console.log(`[PASS Flow E] Mobile 390x844 clean vertical flow (overflow=${overflowPx}px).`);

    if (consoleErrors.length > 0) {
      throw new Error(`FAIL: Console/page errors detected:\n${consoleErrors.join('\n')}`);
    }
    console.log('[OVERALL PASS] All UI-3 & UI-4 live browser verification checks passed with 0 console errors.');
  } finally {
    await browser.close();
    server.close();
  }
})().catch((err) => {
  console.error(err);
  process.exit(1);
});
